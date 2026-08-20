# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class BookscrapeerPipeline:
    def process_item(self, item, spider):
        adaptor = ItemAdapter(item)
        fields = adaptor.field_names()
        prices = ['price_incl', 'price_excl', 'tax','price']
        for price in prices:
            value = adaptor.get(price)
            value = str(value)
            value = value.replace('£', '')
            adaptor[price] = float(value)
        strings = ['category','description']
        for string in strings:
            value = adaptor.get(string)
            adaptor[string] = value.lower()
        availability_string = adaptor.get('availability')
        availability_string = availability_string.split('(')[1]
        availability_string = availability_string.split(' ')[0]
        adaptor['availability'] = int(availability_string)

        reviews = adaptor.get('numbers_of_reviews')
        adaptor['numbers_of_reviews'] = int(reviews)

        star_rating = adaptor.get('stars')
        star_rating = star_rating.split()[1].lower()
        if star_rating == 'one':
            value = 1
        elif star_rating == 'two':
            value = 2
        elif star_rating == "three":
            value = 3
        elif star_rating == 'four':
            value = 4
        elif star_rating == 'five':
            value = 5
        else:
            value = 0
        adaptor['stars'] = value
        return item



