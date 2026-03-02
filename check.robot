*** Settings ***
Library    SeleniumLibrary

# Open browser in Suite Setup.
Suite Setup       Open Browser To Application

# Close browser in Suite Teardown.
Suite Teardown    Close Browser Session

# Login in Test Setup.
Test Setup        Login To Application    Admin    admin123

# Logout in Test Teardown.
Test Teardown     Logout From Application


*** Variables ***
${URL}        https://opensource-demo.orangehrmlive.com/
${BROWSER}    chrome


*** Test Cases ***
Verify Dashboard After Login
    ${title}=    Get Page Title
    Log To Console    ${title}


*** Keywords ***

Open Browser To Application
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Wait Until Element Is Visible    name:username    15s


Close Browser Session
    Close All Browsers


# Create reusable Login To Application keyword.
# Create keyword with arguments.
Login To Application
    [Arguments]    ${username}    ${password}
    Wait Until Element Is Visible    name:username    15s
    Input Text     name:username    ${username}
    Input Text     name:password    ${password}
    Click Button   xpath://button[@type='submit']
    Wait Until Element Is Visible    xpath://h6[text()='Dashboard']    15s


# Create keyword returning value.
Get Page Title
    ${title}=    Get Title
    RETURN    ${title}


# Call one keyword inside another.
Login And Get Title
    Login To Application    Admin    admin123
    ${title}=    Get Page Title
    RETURN    ${title}


Logout From Application
    Click Element    xpath://span[@class='oxd-userdropdown-tab']
    Wait Until Element Is Visible    link:Logout    10s
    Click Link       Logout
    Wait Until Element Is Visible    name:username    15s