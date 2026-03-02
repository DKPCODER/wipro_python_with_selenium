*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}          https://the-internet.herokuapp.com/hovers
${BROWSER}      chrome
${IMAGE1}       xpath://div[@class='example']//div[1]//img[1]
${USER1_TEXT}   xpath://h5[normalize-space()='name: user1']
${IMAGE2}       xpath:(//div[@class='figure'])[2]//img
${USER2_TEXT}   xpath://h5[normalize-space()='name: user2']

*** Test Cases ***
Verify Mouse Hover On Images
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Sleep    2s

    Wait Until Element Is Visible    ${IMAGE1}    10s
    Mouse Over    ${IMAGE1}
    Sleep    2s
    Element Should Be Visible    ${USER1_TEXT}

    Wait Until Element Is Visible    ${IMAGE2}    10s
    Mouse Over    ${IMAGE2}
    Sleep    2s
    Element Should Be Visible    ${USER2_TEXT}

    Sleep    2s
    Close Browser