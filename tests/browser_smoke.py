"""Local Chromium smoke test using synthetic, explicitly labeled API fixtures."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
show={'id':999,'name':'Fixture Drama','type':'Scripted','genres':['Drama'],'premiered':'2026-01-01','network':{'name':'Fixture Network','country':{'code':'MY'}},'rating':{'average':8},'summary':'<p>Test fixture only.</p>','url':'https://www.tvmaze.com/'}
episode={'show':show,'name':'Fixture Episode','season':1,'number':1,'airstamp':'2026-01-01T12:00:00Z'}
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1440,'height':900},service_workers='block')
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    def route(r):
        u=r.request.url
        if 'api.tvmaze.com' in u:
            data=[{'show':show}] if '/search/' in u else [episode]
            r.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body=json.dumps(data))
        elif 'api.themoviedb.org' in u:
            data={'results':[{'id':123,'title':'Fixture Movie','original_title':'Fixture Movie','release_date':'2026-01-01','vote_average':8,'overview':'Fixture only'}]}
            r.fulfill(status=200,content_type='application/json',headers={'Access-Control-Allow-Origin':'*'},body=json.dumps(data))
        elif u.startswith('http://127.0.0.1:'):r.continue_()
        else:r.abort()
    page.route('**/*',route)
    page.goto(f'http://127.0.0.1:{server.server_port}/')
    page.get_by_text('Fixture Drama',exact=True).first.wait_for()
    page.locator('a[href="#live"]').first.click()
    page.get_by_role('button',name='香港',exact=True).click()
    assert page.get_by_text('TVB 翡翠台 Jade',exact=True).count()==1
    assert page.get_by_text('TV1',exact=True).count()==0
    page.get_by_role('button',name='TVB 翡翠台 Jade',exact=False).click()
    page.locator('#modal').wait_for()
    assert page.locator('#modal a[href*="mytvsuper"]').count()==1
    page.locator('#closeModal').click()
    page.locator('a[href="#movies"]').first.click()
    page.get_by_role('button',name='CHARGE',exact=True).click()
    page.locator('#modal [data-action="favorite"]').click()
    page.get_by_role('button',name='▶ 播放',exact=True).click()
    assert 'youtube-nocookie.com/embed/UXqq0ZvbOnk' in page.locator('iframe').get_attribute('src',timeout=15000)
    page.locator('#closeModal').click()
    page.locator('a[href="#library"]').first.click()
    assert page.get_by_text('CHARGE',exact=True).count()>=2
    page.locator('#searchToggle').click();page.locator('#query').fill('Astro');page.locator('#searchSubmit').click()
    page.get_by_text('Astro GO',exact=True).first.wait_for()
    page.locator('a[href="#guide"]').first.click();page.get_by_text('Fixture Episode',exact=False).first.wait_for()
    page.locator('#settings').click();page.locator('#tmdbToken').fill('fixture-key');page.get_by_role('button',name='保存并更新').click()
    page.locator('a[href="#movies"]').first.click();page.get_by_text('Fixture Movie',exact=True).first.wait_for()
    page.locator('#lang').click();assert page.locator('html').get_attribute('lang')=='en'
    page.locator('#theme').click();assert 'light' in page.locator('body').get_attribute('class')
    page.set_viewport_size({'width':390,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors
    print('PASS: initial catalog, regional filters, official destination, favorite, embed URL, history, search, guide, optional TMDB, language, theme, mobile width; no JS runtime errors.')
    browser.close()
server.shutdown()
