*** Settings ***
Library    SeleniumLibrary
Suite Setup       Launch Browser
Suite Teardown    Close Browser

*** Variables ***
${URL}        https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
${BROWSER}    chrome
${USERNAME}   Admin
${PASSWORD}   admin123

*** Keywords ***
Launch Browser
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window

Login
    Wait Until Element Is Visible    name=username    15s
    Input Text    name=username      ${USERNAME}
    Input Text    name=password      ${PASSWORD}
    Click Button  xpath=//button[@type='submit']
    Wait Until Page Contains         Dashboard    15s

*** Test Cases ***
Suite Level Test 1
    Login
    Page Should Contain    Dashboard

Suite Level Test 2
    Login
    Page Should Contain    Dashboard
