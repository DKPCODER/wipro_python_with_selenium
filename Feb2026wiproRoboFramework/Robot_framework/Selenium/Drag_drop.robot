*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}        https://the-internet.herokuapp.com/drag_and_drop
${BROWSER}    firefox
${SOURCE}     xpath://div[@id='column-a']
${TARGET}     xpath://div[@id='column-b']

*** Test Cases ***
Verify Drag And Drop Works
    Open Browser    ${URL}    ${BROWSER}
    Sleep    2s
    Maximize Browser Window
    Sleep    2s
    Wait Until Element Is Visible    ${SOURCE}    10s
    Sleep    2s
    Wait Until Element Is Visible    ${TARGET}    10s
    Sleep    2s
    Drag And Drop    ${SOURCE}    ${TARGET}
    Sleep    2s
    Close Browser