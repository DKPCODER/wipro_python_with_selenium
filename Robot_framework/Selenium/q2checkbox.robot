*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}       https://www.tutorialspoint.com/selenium/practice/check-box.php
${browser}   firefox

*** Test Cases ***
Verify All Tree Checkboxes Using Starts With
    Open Application
    Select All Checkboxes
    Close Application

*** Keywords ***
Open Application
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Wait Until Element Is Visible    xpath://ul[@id='bs_main']

Select All Checkboxes
    ${elements}=    Get WebElements    xpath://input[starts-with(@id,'c_bs_')]
    FOR    ${element}    IN    @{elements}
        Click Element    ${element}
    END

Close Application
    Sleep    2s
    Close Browser
