*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}       https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php
${browser}   chrome

*** Test Cases ***
Select State From Dropdown
    Open Browser    ${url}    ${browser}
    Maximize Browser Window

    Scroll Element Into View    id=state
    Wait Until Element Is Visible    id=state    10s

    Select From List By Label    id=state    Uttar Pradesh
    Sleep    2s

    ${selected}=    Get Selected List Label    id=state
    Log    Selected State: ${selected}

    Close Browser
