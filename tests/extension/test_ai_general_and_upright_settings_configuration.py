'''This test suite contains test cases related to the General and Upright Settings configuration in the Infinity AI Chrome Extension.'''
from playwright.sync_api import expect

def test_general_settings_configuration(browser_context):
    # Unpack the session
    context, extension_id, page_upright = browser_context

    # Open the pre-authenticated Extension UI
    page_ext = context.new_page()
    page_ext.goto(f"chrome-extension://{extension_id}/index.html")
    page_ext.wait_for_load_state("load")
     
    expect(page_ext.get_by_text("Available Credits:")).to_be_visible()
    page_ext.locator("path").first.click()
    expect(page_ext.get_by_text("Marketplace Settings")).to_be_visible()
    page_ext.get_by_text("General").click()
    expect(page_ext.get_by_text("General Settings")).to_be_visible()
    
    page_ext.get_by_text("Flexible").click()
    page_ext.get_by_text("Strict").click()
    page_ext.get_by_text("Flexible").click()
    expect(page_ext.get_by_text("Flexible mode: Title length")).to_be_visible()
    page_ext.get_by_text("Strict").click()
    expect(page_ext.get_by_text("Strict mode: Title will be")).to_be_visible()
    
    # page_ext.locator("[id=\"slider-thumb-:r2:\"]").click()
    page_ext.locator(".chakra-slider").first.click()
    # page_ext.locator("[id=\"slider-thumb-:r2:\"]").click()
    # page_ext.locator("[id=\"slider-track-:r2:\"]").click()
    # page_ext.locator("[id=\"slider-thumb-:r2:\"]").click()
    # page_ext.locator("[id=\"slider-track-:r2:\"]").click()
    page_ext.locator(".chakra-slider").first.click()
    # page_ext.locator("[id=\"slider-thumb-:r2:\"]").click()
    page_ext.locator(".chakra-slider").first.click()
    page_ext.locator(".chakra-slider").first.click()
    # page_ext.locator("[id=\"slider-track-:r2:\"]").click()
    # page_ext.locator("[id=\"slider-track-:r2:\"]").click()
    # page_ext.locator("[id=\"slider-thumb-:r2:\"]").click()
    page_ext.locator(".chakra-slider__filled-track").first.click()
    page_ext.locator(".chakra-slider__filled-track").first.click()
    
    page_ext.locator("span").first.click()
    page_ext.locator("span").first.click()
    page_ext.locator("span").nth(3).click()
    page_ext.locator("span").nth(3).click()
    page_ext.locator("span").nth(4).click()
    page_ext.locator("span").nth(4).click()
    
    page_ext.locator("div:nth-child(5) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(5) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(6) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(6) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(7) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(7) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.get_by_text("Back").click()
    
    page_ext.locator("div:nth-child(5)").first.click()
    page_ext.locator("span").first.click()
    page_ext.locator("span").first.click()
    page_ext.locator("span").nth(3).click()
    page_ext.locator("span").nth(2).click()
    page_ext.locator("span").nth(5).click()
    page_ext.locator("span").nth(4).click()
    
    page_ext.locator("div:nth-child(7) > .chakra-stack.css-1ah455t > div:nth-child(2) > .chakra-radio > .chakra-radio__control").click()
    page_ext.locator("div:nth-child(7) > .chakra-stack.css-1ah455t > div > .chakra-radio > .chakra-radio__control").first.click()
    page_ext.locator(".chakra-switch__track.css-1h1mf82").first.click()
    page_ext.locator(".chakra-switch__track.css-1h1mf82").first.click()
    
    page_ext.locator("div:nth-child(5) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(5) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(6) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(6) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(7) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(7) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(8) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(8) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    
    page_ext.locator(".chakra-stack.css-anuytn > .chakra-stack > .chakra-switch > .chakra-switch__track > .chakra-switch__thumb").first.click()
    expect(page_ext.get_by_text("Apply this for all users")).to_be_visible()
    expect(page_ext.get_by_text("Allow users to change")).to_be_visible()
    
    page_ext.locator(".chakra-stack.css-anuytn > .chakra-stack.css-1jjq5p5 > .chakra-switch > .chakra-switch__track").first.click()
    page_ext.locator("div:nth-child(10) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    expect(page_ext.get_by_text("Apply this for all users")).to_be_visible()
    
    page_ext.locator("div:nth-child(10) > .chakra-stack.css-1jjq5p5 > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(11) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    expect(page_ext.get_by_text("Apply this for all users")).to_be_visible()
    
    page_ext.locator("div:nth-child(11) > .chakra-stack.css-1jjq5p5 > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(12) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    expect(page_ext.get_by_role("textbox", name="Enter your disclaimer here")).to_be_visible()
    
    page_ext.locator("div:nth-child(12) > div > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(12) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator(".css-8atqhb > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator(".css-8atqhb > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    expect(page_ext.get_by_text("Position Top")).to_be_visible()
    
    page_ext.locator("div:nth-child(13) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(13) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    expect(page_ext.get_by_role("textbox", name="Enter your instructions for")).to_be_visible()
    
    page_ext.locator("div:nth-child(14) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.locator("div:nth-child(14) > .chakra-stack > .chakra-switch > .chakra-switch__track").click()
    page_ext.get_by_text("Back").click()

    # Close the tab to keep state clean
    page_ext.close()