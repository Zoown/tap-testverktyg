import re

from behave import given, then, when
from playwright.sync_api import expect


NAVIGATION = {
    "Katalog": "catalog",
    "Lägg till bok": "add-book",
    "Mina böcker": "favorites",
}


@given('att användaren öppnar Läslistan')
def step_open_reading_list(context):
    context.page.goto(context.base_url)


@when('användaren går till "{view_name}"')
def step_go_to_view(context, view_name):
    context.page.get_by_test_id(NAVIGATION[view_name]).click()


@when('användaren favoritmarkerar boken "{title}"')
def step_toggle_favorite(context, title):
    context.page.get_by_test_id(f"star-{title}").click()


@when('användaren fyller i titel "{title}"')
def step_fill_title(context, title):
    context.page.get_by_test_id("add-input-title").fill(title)


@when('användaren fyller i författare "{author}"')
def step_fill_author(context, author):
    context.page.get_by_test_id("add-input-author").fill(author)


@when('användaren sparar boken')
def step_save_book(context):
    context.page.get_by_test_id("add-submit").click()


@then('visas katalogen')
def step_catalog_is_visible(context):
    expect(context.page.get_by_test_id("catalog")).to_be_disabled()
    expect(context.page.get_by_text("Sidan för dig som gillar att läsa")).to_be_visible()


@then('boken "{title}" syns i katalogen')
def step_book_is_visible_in_catalog(context, title):
    book = context.page.locator(".catalog .book").filter(has_text=title)
    expect(book).to_be_visible()


@then('katalogen visar titel "{title}" och författare "{author}"')
def step_book_with_author_is_visible_in_catalog(context, title, author):
    book = context.page.locator(".catalog .book").filter(has_text=title).filter(has_text=author)
    expect(book).to_be_visible()


@then('boken "{title}" är markerad som favorit')
def step_book_is_favorite(context, title):
    star = context.page.get_by_test_id(f"star-{title}")
    expect(star).to_have_class(re.compile("selected"))


@then('boken "{title}" är inte markerad som favorit')
def step_book_is_not_favorite(context, title):
    star = context.page.get_by_test_id(f"star-{title}")
    expect(star).not_to_have_class(re.compile("selected"))


@then('knappen för att lägga till bok är inaktiverad')
def step_add_button_is_disabled(context):
    expect(context.page.get_by_test_id("add-submit")).to_be_disabled()


@then('knappen för att lägga till bok är aktiv')
def step_add_button_is_enabled(context):
    expect(context.page.get_by_test_id("add-submit")).to_be_enabled()


@then('visas texten för tom favoritlista')
def step_empty_favorites_text_is_visible(context):
    expect(context.page.get_by_text("När du valt, kommer dina favoritböcker att visas här.")).to_be_visible()


@then('boken "{title}" syns i Mina böcker')
def step_book_is_visible_in_favorites(context, title):
    favorite = context.page.locator("li").filter(has_text=title)
    expect(favorite).to_be_visible()