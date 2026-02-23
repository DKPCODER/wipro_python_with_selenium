*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}    https://the-internet.herokuapp.com/

*** Test Cases ***
Verify Login Scenario With Valid Credentials
    Open Browser    ${url}    chrome
    Maximize Browser Window
    Set Selenium Implicit Wait    3s

    Go To    ${url}
    Sleep    2s
    Reload Page
    Sleep    2s

    Close Browser