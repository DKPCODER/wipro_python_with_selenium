*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}        https://www.tutorialspoint.com/selenium/practice/droppable.php
${BROWSER}    chrome
${SOURCE}     xpath://div[@id='draggable']
${TARGET}     xpath://div[@id='droppable']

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