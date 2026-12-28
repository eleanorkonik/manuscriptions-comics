"""Run with Python Playwright and Chromium. Set CHROMIUM_PATH for a custom binary."""
import os
from playwright.sync_api import expect, sync_playwright

URL = os.getenv('READER_URL', 'https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/')


def check_reader(page):
    page.goto(URL + '#page-28', wait_until='domcontentloaded')
    last = page.locator('section.page').count()
    assert last >= 28
    overlay = page.locator('#zoom-overlay')
    zoom = page.locator('#zoom-img')

    def image(number):
        return page.locator(f'#page-{number} img')

    def check_zoom(number):
        expect(overlay).to_be_visible()
        expect(page.locator('#zoom-position')).to_have_text(f'Page {number} of {last}')
        expect(zoom).to_have_attribute('src', image(number).evaluate('img => img.src'))
        zoom.evaluate('img => img.decode()')
        print('Zoom', number, 'of', last)

    def close_on(number):
        page.locator('#zoom-close-btn').tap()
        expect(overlay).to_be_hidden()
        expect(image(number)).to_be_in_viewport(ratio=0.5)
        image(number).evaluate('img => img.decode()')
        print('Returned to', number)

    image(28).tap()
    check_zoom(28)
    page.locator('#nav-prev-btn').tap()
    check_zoom(27)
    page.locator('#nav-next-btn').tap()
    check_zoom(28)
    close_on(28)
    image(28).tap()
    page.locator('#nav-last-btn').tap()
    check_zoom(last)
    expect(page.locator('#nav-next-btn')).to_be_disabled()
    close_on(last)


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
        print('Chromium', browser.version, '390 x 844 touch')
        mobile = browser.new_page(viewport={'width': 390, 'height': 844},
                                  is_mobile=True, has_touch=True)
        check_reader(mobile)
        browser.close()
