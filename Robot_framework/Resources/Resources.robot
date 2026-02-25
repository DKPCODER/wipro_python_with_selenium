*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}        https://www.saucedemo.com/
${BROWSER}    chrome
${USERNAME}   standard_user
${PASSWORD}   secret_sauce

${USERNAME_FIELD}    id=user-name
${PASSWORD_FIELD}    id=password
${LOGIN_BUTTON}      id=login-button
${PRODUCT_TITLE}     xpath=//span[text()='Products']

*** Keywords ***
Open Browser To SauceDemo
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Wait Until Element Is Visible    ${USERNAME_FIELD}

Login To SauceDemo
    Input Text    ${USERNAME_FIELD}    ${USERNAME}
    Input Text    ${PASSWORD_FIELD}    ${PASSWORD}
    Click Button    ${LOGIN_BUTTON}

Verify Successful Login
    Wait Until Element Is Visible    ${PRODUCT_TITLE}
    Element Should Be Visible    ${PRODUCT_TITLE}

Close SauceDemo Browser
    Close Browser
