*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}        https://www.saucedemo.com/
${BROWSER}    chrome
${USERNAME}   standard_user
${PASSWORD}   secret_sauce

*** Test Cases ***
Login To SauceDemo With Valid Credentials
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Wait Until Element Is Visible    //input[@id='user-name']    10s
    Click Element    //input[@id='user-name']
    Input Text       //input[@id='user-name']    ${USERNAME}
    Click Element    //input[@id='password']
    Input Text       //input[@id='password']    ${PASSWORD}
    Click Button     //input[@id='login-button']
    Sleep    5s
    Close Browser
