*** Settings ***
Library    SeleniumLibrary
Suite Setup       Open Browser And Navigate
Suite Teardown    Close All Browsers

*** Variables ***
${URL}        https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
${BROWSER}    chrome
${USERNAME}   Admin
${PASSWORD}   admin123

*** Keywords ***
Open Browser And Navigate
    Open Browser    about:blank    ${BROWSER}
    Maximize Browser Window
    Go To    ${URL}
    Wait Until Page Contains Element    xpath=//input[@name='username']    20s

Login
    Wait Until Element Is Visible    xpath=//input[@name='username']    20s
    Input Text    xpath=//input[@name='username']    ${USERNAME}
    Input Text    xpath=//input[@name='password']    ${PASSWORD}
    Click Button  xpath=//button[@type='submit']
    Wait Until Page Contains Element    xpath=//h6[text()='Dashboard']    20s

*** Test Cases ***
Suite Level Test 1
    Login

Suite Level Test 2
    Go To    ${URL}
    Login
