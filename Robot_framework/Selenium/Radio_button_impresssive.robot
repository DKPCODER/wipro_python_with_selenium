*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${url}      https://example.com
${browser}  chrome

*** Test Cases ***
Verify Checkboxes
    Open Application
    Select Checkboxes
    Close Application

*** Keywords ***
Open Application
    Open Browser    ${url}    ${browser}
    Maximize Browser Window
    Wait Until Element Is Visible    xpath://input[@id='c_bs_1']

Select Checkboxes
    Click Element    xpath://input[@id='c_bs_1']
    Click Element    xpath://input[@id='c_bs_2']

Close Application
    Sleep    3s
    Close Browser
