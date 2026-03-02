*** Settings ***
Library    SeleniumLibrary
Suite Setup       Open Browser To Application
Suite Teardown    Close Browser Session
Test Setup        Login To Application    Admin    admin123
Test Teardown     Logout From Application


*** Variables ***
${URL}        https://opensource-demo.orangehrmlive.com/
${BROWSER}    chrome


*** Test Cases ***
Verify Dashboard After Login
    ${title}=    Login And Get Title
    Log To Console    ${title}


*** Keywords ***

Open Browser To Application
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Wait Until Element Is Visible    name:username    10s


Close Browser Session
    Close All Browsers


Login To Application
    [Arguments]    ${username}    ${password}
    Input Text     name:username    ${username}
    Input Text     name:password    ${password}
    Click Button   xpath://button[@type='submit']
    Wait Until Element Is Visible    xpath://h6[text()='Dashboard']    10s


Get Page Title
    ${title}=    Get Title
    [Return]    ${title}


Login And Get Title
    Login To Application    Admin    admin123
    ${title}=    Get Page Title
    [Return]    ${title}


Logout From Application
    Click Element    xpath://span[@class='oxd-userdropdown-tab']
    Wait Until Element Is Visible    link:Logout    5s
    Click Link       Logout
    Wait Until Element Is Visible    name:username    10s