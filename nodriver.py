import nodriver as uc

async def main():
    # Launches a browser that is nearly impossible to detect as a bot
    browser = await uc.start()
    page = await browser.get('https://www.google.com/search?q=your+query')
    
    # It handles the cookies and stealth automatically
    content = await page.get_content()
    print(content)

if __name__ == '__main__':
    uc.loop().run_until_complete(main())
