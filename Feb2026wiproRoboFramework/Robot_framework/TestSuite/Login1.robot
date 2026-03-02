*** Settings ***
Library    SeleniumLibrary
Resource    ../Resources/Resources.robot

*** Test Cases ***
Verify SauceDemo Login With Valid Credentials
    Open Browser To SauceDemo
    Login To SauceDemo
    Verify Successful Login
    Sleep    20s
    Close SauceDemo Browser
