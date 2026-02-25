*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}    https://www.amazon.in/

*** Test Cases ***
Verify Link Texts
    Open Browser    ${URL}    firefox
    Maximize Browser Window
    Set Selenium Implicit Wait    5s

    @{links}=    Get WebElements    xpath://a

    FOR    ${link}    IN    @{links}
        ${text}=    Get Text    ${link}
        ${href}=    Get Element Attribute    ${link}    href
        Log To Console    Text: ${text}
        Log To Console    URL: ${href}
    END

    Close Browser