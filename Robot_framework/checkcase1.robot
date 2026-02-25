*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}        https://practice.automationtesting.in/shop/
${BROWSER}    chrome


*** Test Cases ***
Add Android Product To Basket
    Open Browser    ${URL}    ${BROWSER}

    Wait Until Element Is Visible    xpath://li[@class='post-169 product type-product status-publish product_cat-android product_tag-android has-post-title no-post-date has-post-category has-post-tag has-post-comment has-post-author first instock sale downloadable taxable shipping-taxable purchasable product-type-simple']//a[@class='button product_type_simple add_to_cart_button ajax_add_to_cart'][normalize-space()='Add to basket']    10s
    Scroll Element Into View    xpath://li[@class='post-169 product type-product status-publish product_cat-android product_tag-android has-post-title no-post-date has-post-category has-post-tag has-post-comment has-post-author first instock sale downloadable taxable shipping-taxable purchasable product-type-simple']//a[@class='button product_type_simple add_to_cart_button ajax_add_to_cart'][normalize-space()='Add to basket']
    Click Element    xpath://li[@class='post-169 product type-product status-publish product_cat-android product_tag-android has-post-title no-post-date has-post-category has-post-tag has-post-comment has-post-author first instock sale downloadable taxable shipping-taxable purchasable product-type-simple']//a[@class='button product_type_simple add_to_cart_button ajax_add_to_cart'][normalize-space()='Add to basket']
    Sleep    3s
    Wait Until Element Is Visible   xpath://a[@title='View Basket']
    Scroll Element Into View        xpath://a[@title='View Basket']
    click Element    xpath://a[@title='View Basket']
    Sleep  3s
    Wait Until Element Is Visible   xpath://a[@class='checkout-button button alt wc-forward']
    Scroll Element Into View        xpath://a[@class='checkout-button button alt wc-forward']
    Click Element       xpath://a[@class='checkout-button button alt wc-forward']
    Sleep    2s
    Input Text    id:billing_first_name    Deepak
    Sleep    1s
    Input Text    id:billing_last_name     Kumar
    Sleep    1s
    Input Text    id:billing_company       Landan Tech
    Sleep    1s
    Input Text    id:billing_email         deepak@test.com
    Sleep    1s
    Input Text    id:billing_phone         9876543210
    Sleep    1s


    Click Element    xpath://span[@id='select2-billing_country-container']
    Sleep    2s

    Wait Until Element Is Visible    xpath://div[@id='select2-drop']    10s
    Input Text    xpath://div[@id='select2-drop']//input    India
    Sleep    1s

    Press Keys    xpath://div[@id='select2-drop']//input    ENTER
    Sleep    1s

#    Input Text    id:billing_address_1     MG Road
#    Sleep    1s
#    Input Text    id:billing_address_2     Near Metro Station
#    Sleep    1s
#    Input Text    id:billing_city          Hyderabad
#    Sleep    1s
#
#    Click Element    xpath://span[@id='select2-billing_state-container']
#    Sleep    1s
#    Input Text       xpath://input[@class='select2-search__field']    Telangana
#    Sleep    1s
#    Press Keys       xpath://input[@class='select2-search__field']    ENTER
#    Sleep    1s
#
#    Input Text    id:billing_postcode      500001
#    Sleep    1s
#
#    Input Text    id:order_comments    Please deliver between 10 AM to 6 PM
#    Sleep    1s
#
#    Click Element    id:payment_method_cod
#    Sleep    2s

    Close Browser