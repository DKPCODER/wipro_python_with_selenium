*** Settings ***
Library    SeleniumLibrary
Library    Collections

*** Variables ***
${URL}        https://www.amazon.in/
${BROWSER}    chrome
${SELL}       xpath://a[normalize-space()='Sell']
${MOBILES}    xpath://a[normalize-space()='Mobiles']

*** Test Cases ***
Verify Context And Double Click
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Sleep    3s
    Wait Until Element Is Visible    ${SELL}    10s
    Open Context Menu    ${SELL}
    Sleep    2s
    Double Click Element    ${MOBILES}
    Sleep    2s
    Close Browser