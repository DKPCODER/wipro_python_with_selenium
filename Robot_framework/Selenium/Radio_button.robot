*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}    https://rahulshettyacademy.com/AutomationPractice/
${browser}    chrome

*** Test Cases ***
Verify Radio Button Option3
    Open Application
    Select Option3 Radio Button
    Close Application

*** Keywords ***
Open Application
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Wait Until Element Is Visible    xpath://input[@value='radio3']

Select Option3 Radio Button
    Click Element    //input[@id='checkBoxOption3']

Close Application
    Sleep    10s
    Close Browser
