*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}    https://rahulshettyacademy.com/AutomationPractice/
${browser}    firefox

*** Test Cases ***
Verify Multiselect Checkboxes
    Open Application
    Select All Checkboxes
    Close Application

*** Keywords ***
Open Application
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Wait Until Element Is Visible      //ul[@id='bs_main']

Select All Checkboxes
    ${elements}=    Get WebElements    //ul[@id='bs_main']
    FOR    ${element}    IN    @{elements}
        Sleep    3s
        Click Element    ${element}
    END

Close Application
    Close Browser
