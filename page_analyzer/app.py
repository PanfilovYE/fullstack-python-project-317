from pathlib import Path
from typing import Annotated
from urllib.parse import urlparse

import httpx
from fastapi import Depends, FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import and_, func
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from starlette.middleware.sessions import SessionMiddleware

from page_analyzer.database import get_session
from page_analyzer.models import Url, UrlCheck
from page_analyzer.seo import extract_seo
from page_analyzer.settings import settings

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)

app.mount('/static', StaticFiles(directory=BASE_DIR / 'static'), name='static')

templates = Jinja2Templates(directory=BASE_DIR / 'templates')

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def flash(request: Request, message: str, category: str = 'success') -> None:
    messages = request.session.get('flash', [])
    messages.append({'message': message, 'category': category})
    request.session['flash'] = messages


def get_flashed_messages(request: Request) -> list:
    return request.session.pop('flash', [])


def normalize_url(raw: str) -> str:
    parsed = urlparse(raw)
    return f'{parsed.scheme.lower()}://{parsed.netloc.lower()}'


@app.get('/', response_class=HTMLResponse, name='index')
def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name='index.html',
        context={'messages': get_flashed_messages(request)},
    )


@app.post('/urls', name='urls_create')
async def urls_create(
    request: Request,
    session: SessionDep,
    url: str = Form(''),
):
    errors = []
    if not url:
        errors.append('URL обязателен')
    elif len(url) > 255:
        errors.append('URL длиннее 255 символов')
    else:
        parsed = urlparse(url)
        if (
            parsed.scheme not in ('http', 'https')
            or not parsed.netloc
            or '.' not in parsed.netloc
            or parsed.netloc.startswith('.')
        ):
            errors.append('Некорректный URL')

    if errors:
        for error in errors:
            flash(request, error, 'danger')
        return templates.TemplateResponse(
            request=request,
            name='index.html',
            context={
                'messages': get_flashed_messages(request),
                'url': url,
            },
            status_code=422,
        )

    normalized = normalize_url(url)

    result = await session.exec(select(Url).where(Url.name == normalized))
    existing = result.first()

    if existing:
        flash(request, 'Страница уже существует', 'info')
        return RedirectResponse(
            url=request.url_for('url_show', id=existing.id),
            status_code=303,
        )

    new_url = Url(name=normalized)
    session.add(new_url)
    await session.commit()
    await session.refresh(new_url)

    flash(request, 'Страница успешно добавлена', 'success')
    return RedirectResponse(
        url=request.url_for('url_show', id=new_url.id),
        status_code=303,
    )


@app.get('/urls', response_class=HTMLResponse, name='urls_list')
async def urls_list(request: Request, session: SessionDep):
    last_check_subq = (
        select(
            UrlCheck.url_id,
            func.max(UrlCheck.created_at).label('last_created_at'),
        )
        .group_by(UrlCheck.url_id)
        .subquery()
    )

    stmt = (
        select(Url, UrlCheck)
        .outerjoin(last_check_subq, Url.id == last_check_subq.c.url_id)
        .outerjoin(
            UrlCheck,
            and_(
                UrlCheck.url_id == last_check_subq.c.url_id,
                UrlCheck.created_at == last_check_subq.c.last_created_at,
            ),
        )
        .order_by(Url.created_at.desc())
    )

    result = await session.exec(stmt)
    rows = result.all()

    urls_with_checks = [
        {'url': url, 'last_check': check} for url, check in rows
    ]

    return templates.TemplateResponse(
        request=request,
        name='urls.html',
        context={
            'urls': urls_with_checks,
            'messages': get_flashed_messages(request),
        },
    )


@app.get('/urls/{id}', response_class=HTMLResponse, name='url_show')
async def url_show(
    request: Request,
    id: int,
    session: SessionDep,
):
    url = await session.get(Url, id)
    if not url:
        flash(request, 'Страница не найдена', 'danger')
        return RedirectResponse(
            url=request.url_for('urls_list'),
            status_code=303,
        )

    checks_result = await session.exec(
        select(UrlCheck)
        .where(UrlCheck.url_id == id)
        .order_by(UrlCheck.created_at.desc()),
    )
    checks = checks_result.all()

    return templates.TemplateResponse(
        request=request,
        name='url.html',
        context={
            'url': url,
            'checks': checks,
            'messages': get_flashed_messages(request),
        },
    )


@app.post('/urls/{id}/checks', name='url_checks_create')
async def url_checks_create(
    request: Request,
    id: int,
    session: SessionDep,
):
    url = await session.get(Url, id)
    if not url:
        flash(request, 'Страница не найдена', 'danger')
        return RedirectResponse(
            url=request.url_for('urls_list'),
            status_code=303,
        )

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url.name)
            response.raise_for_status()
    except httpx.HTTPError:
        flash(request, 'Произошла ошибка при проверке', 'danger')
        return RedirectResponse(
            url=request.url_for('url_show', id=id),
            status_code=303,
        )

    seo = extract_seo(response.text)
    check = UrlCheck(
        url_id=id,
        status_code=response.status_code,
        h1=seo['h1'],
        title=seo['title'],
        description=seo['description'],
    )
    session.add(check)
    await session.commit()

    flash(request, 'Страница успешно проверена', 'success')
    return RedirectResponse(
        url=request.url_for('url_show', id=id),
        status_code=303,
    )
