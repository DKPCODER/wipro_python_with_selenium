*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}          https://opensource-demo.orangehrmlive.com/web/index.php/auth/login
${BROWSER}      firefox
${USERNAME}     Admin
${PASSWORD}     admin123

${USERNAME_FIELD}    //input[@name='username']
${PASSWORD_FIELD}    //input[@name='password']
${LOGIN_BUTTON}      //button[@type='submit']
${DASHBOARD_HEADER}  //h6[text()='Dashboard']

*** Test Cases ***
Verify Login With Valid Credentials
    Open The Browser
    Login With Valid Credentials
    Verify Successful Login
    Sleep    20s
    Close Browser

*** Keywords ***
Open The Browser
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Wait Until Element Is Visible    ${USERNAME_FIELD}

Login With Valid Credentials
    Input Text    ${USERNAME_FIELD}    ${USERNAME}
    Input Text    ${PASSWORD_FIELD}    ${PASSWORD}
    Click Button    ${LOGIN_BUTTON}

Verify Successful Login
    Wait Until Element Is Visible    ${DASHBOARD_HEADER}
    Element Should Be Visible    ${DASHBOARD_HEADER}
