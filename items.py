# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class BookscraperItem(scrapy.Item):
    # define the fields for your item here like:
    url = scrapy.Field()
    title = scrapy.Field()
    upc = scrapy.Field()
    product_type = scrapy.Field()
    price_excl = scrapy.Field()
    price_incl = scrapy.Field()
    tax = scrapy.Field()
    availability = scrapy.Field()
    numbers_of_reviews = scrapy.Field()
    description = scrapy.Field()
    category = scrapy.Field()
    stars = scrapy.Field()
    price = scrapy.Field()
    pass
