*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}       https://the-internet.herokuapp.com/javascript_alerts
${browser}   chrome

*** Test Cases ***
Verify JavaScript Alerts
    Open Browser    ${url}    ${browser}
    Maximize Browser Window

    # 1️⃣ JS Alert
    Click Button    Click for JS Alert
    Handle Alert    action=ACCEPT

    # 2️⃣ JS Confirm
    Click Button    Click for JS Confirm
    Handle Alert    action=DISMISS

    # 3️⃣ JS Prompt
    Click Button    Click for JS Prompt
    Input Text Into Alert    Hello Deepak
    Handle Alert    action=ACCEPT

    Sleep    2s
    Close Browser
