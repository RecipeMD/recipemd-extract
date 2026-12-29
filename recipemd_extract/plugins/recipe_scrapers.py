from recipe_scrapers import scrape_html, WebsiteNotImplementedError
from recipemd.data import Recipe, RecipeParser, Ingredient


def extract(url, soup):
	# recipe_scrapers needs the page's address to choose a scraper
	if not url:
		return None

	try:
		scraper = scrape_html(html=soup.saved_html, org_url=url, online=soup.saved_html is None)
	except WebsiteNotImplementedError:
		return None

	try:
		description = f'![]({scraper.image()})'
	except NotImplementedError:
		description = ''

	recipe = Recipe(
		title=scraper.title(),
		description=description,
		yields=[RecipeParser.parse_amount(scraper.yields())],
		ingredients=[Ingredient(name=ingred) for ingred in scraper.ingredients()],
		instructions=scraper.instructions(),
	)

	return recipe
