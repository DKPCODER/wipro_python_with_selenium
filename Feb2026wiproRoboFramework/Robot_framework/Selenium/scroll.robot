*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}    https://www.amazon.in/

*** Test Cases ***
Verify Sell Link
    Open Browser    ${url}    chrome
    Maximize Browser Window

    Wait Until Page Contains Element    xpath://a[contains(text(),'Sell')]    20s
    Execute JavaScript    window.scrollTo(0, document.body.scrollHeight)
    Click Element    xpath://a[contains(text(),'Sell')]

    Wait Until Page Contains Element    xpath://h1    20s
    Close Browser