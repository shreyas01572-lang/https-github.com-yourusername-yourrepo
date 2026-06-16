from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from restaurants.models import Restaurant, FoodItem, Review

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds the database with expanded test data containing multiple restaurants and cities'

    def handle(self, *args, **kwargs):
        self.stdout.write('Clearing existing restaurant and food data to refresh seed...')
        # Clear existing models to prevent duplicates
        FoodItem.objects.all().delete()
        Restaurant.objects.all().delete()
        Review.objects.all().delete()
        
        self.stdout.write('Seeding database with multi-city restaurants...')
        
        # 1. Retrieve or Create Users
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'user_type': 'admin',
                'is_staff': True,
                'is_superuser': True,
                'phone': '1234567890',
                'address': 'Admin Office, Food Court Road'
            }
        )
        if created:
            admin.set_password('admin123')
            admin.save()
            self.stdout.write('Created Admin: admin/admin123')

        owner, created = User.objects.get_or_create(
            username='owner',
            defaults={
                'email': 'owner@example.com',
                'user_type': 'owner',
                'phone': '9876543210',
                'address': 'Restaurant HQ, Chef Lane'
            }
        )
        if created:
            owner.set_password('owner123')
            owner.save()
            self.stdout.write('Created Owner: owner/owner123')

        customer, created = User.objects.get_or_create(
            username='shreyas',
            defaults={
                'email': 'shreyas@example.com',
                'user_type': 'customer',
                'phone': '9988776655',
                'address': '123 Sweet Home, Bangalore'
            }
        )
        if created:
            customer.set_password('shreyas123')
            customer.save()
            self.stdout.write('Created Customer: shreyas/shreyas123')

        # 2. Define Restaurants across multiple cities
        restaurants_data = [
            # Bangalore
            {
                'name': "Shreyas Foods",
                'city': "Bangalore",
                'address': "456 Gourmet Boulevard, Bangalore",
                'cuisine': "Indian Fusion",
                'rating': 4.8,
                'image': "restaurants/shreyas_foods.png",
                'menu': [
                    {'name': 'Butter Chicken Fusion', 'category': 'Main Course', 'price': 320.00, 'description': 'Tender chicken in a rich, creamy, buttery tomato sauce with special fusion spices.'},
                    {'name': 'Garlic Naan', 'category': 'Starter', 'price': 60.00, 'description': 'Freshly baked tandoori flatbread brushed with garlic and butter.'},
                    {'name': 'Shreyas Special Biryani', 'category': 'Main Course', 'price': 350.00, 'description': 'Aromatic long-grain basmati rice cooked with exotic herbs and slow-cooked vegetables/meat.'},
                    {'name': 'Gulab Jamun with Rabri', 'category': 'Dessert', 'price': 120.00, 'description': 'Hot fried milk solids in syrup served over chilled sweet condensed milk.'},
                    {'name': 'Masala Chai Latte', 'category': 'Beverage', 'price': 50.00, 'description': 'Spiced Indian tea infused with creamy milk.'}
                ]
            },
            {
                'name': "Pizza Express",
                'city': "Bangalore",
                'address': "789 Italian Street, Bangalore",
                'cuisine': "Italian",
                'rating': 4.5,
                'image': "restaurants/pizza_express.png",
                'menu': [
                    {'name': 'Margherita Pizza', 'category': 'Main Course', 'price': 299.00, 'description': 'Classic pizza with fresh mozzarella, basil leaves, and marinara sauce.'},
                    {'name': 'Pepperoni Feast', 'category': 'Main Course', 'price': 399.00, 'description': 'Loaded pepperoni with mozzarella cheese on thin crust.'},
                    {'name': 'Garlic Breadsticks', 'category': 'Starter', 'price': 110.00, 'description': 'Baked dough sticks brushed with garlic butter and parsley.'},
                    {'name': 'Tiramisu Cup', 'category': 'Dessert', 'price': 150.00, 'description': 'Traditional espresso-flavored Italian cake with cocoa powder.'}
                ]
            },
            # Mumbai
            {
                'name': "The Taj Cafe",
                'city': "Mumbai",
                'address': "Apollo Bunder, Colaba, Mumbai",
                'cuisine': "Indian Fusion",
                'rating': 4.9,
                'menu': [
                    {'name': 'Colaba Fish Tikka', 'category': 'Starter', 'price': 420.00, 'description': 'Local coastal fish marinated in signature tandoori spices and grilled.'},
                    {'name': 'Taj Paneer Lababdar', 'category': 'Main Course', 'price': 340.00, 'description': 'Cottage cheese chunks simmered in a spiced tomato and cashew gravy.'},
                    {'name': 'Mango Kulfi Bowl', 'category': 'Dessert', 'price': 160.00, 'description': 'Traditional Indian frozen dessert flavored with rich Alphonso mango pulp.'}
                ]
            },
            {
                'name': "Golden Dragon",
                'city': "Mumbai",
                'address': "Marine Drive Promenade, Mumbai",
                'cuisine': "Chinese",
                'rating': 4.6,
                'menu': [
                    {'name': 'Szechuan Chili Paneer', 'category': 'Starter', 'price': 260.00, 'description': 'Crispy cottage cheese tossed with bell peppers, onion, and hot Szechuan sauce.'},
                    {'name': 'Hakka Noodles', 'category': 'Main Course', 'price': 280.00, 'description': 'Stir-fried noodles loaded with shredded vegetables and soya sauce.'},
                    {'name': 'Jasmine Green Tea', 'category': 'Beverage', 'price': 90.00, 'description': 'Fragrant hot tea leaves steamed with fresh jasmine flowers.'}
                ]
            },
            # Delhi
            {
                'name': "Burger Castle",
                'city': "Delhi",
                'address': "Connaught Place, New Delhi",
                'cuisine': "American",
                'rating': 4.4,
                'menu': [
                    {'name': 'Double Cheese Beast Burger', 'category': 'Main Course', 'price': 240.00, 'description': 'Two grilled potato-flour patties loaded with double cheddar cheese, lettuce, and smokehouse sauce.'},
                    {'name': 'Loaded Crinkle Fries', 'category': 'Starter', 'price': 140.00, 'description': 'Crinkle-cut french fries topped with hot cheese sauce and jalapeño bits.'},
                    {'name': 'Chocolate Fudge Milkshake', 'category': 'Beverage', 'price': 160.00, 'description': 'Creamy chocolate ice cream blended with dark chocolate fudge sauce.'}
                ]
            },
            # Chennai
            {
                'name': "Bistro Asia",
                'city': "Chennai",
                'address': "102 Nungambakkam High Road, Chennai",
                'cuisine': "Chinese",
                'rating': 4.3,
                'menu': [
                    {'name': 'Veg Spring Rolls', 'category': 'Starter', 'price': 180.00, 'description': 'Crispy fried wrappers stuffed with seasoned cabbage, carrots, and glass noodles.'},
                    {'name': 'Kung Pao Chicken', 'category': 'Main Course', 'price': 310.00, 'description': 'Stir-fried diced chicken with roasted peanuts, vegetables, and dried chili peppers.'}
                ]
            },
            {
                'name': "Southern Spice",
                'city': "Chennai",
                'address': "Mylapore Bazar Road, Chennai",
                'cuisine': "Indian Fusion",
                'rating': 4.7,
                'menu': [
                    {'name': 'Ghee Roast Dosa Platter', 'category': 'Main Course', 'price': 160.00, 'description': 'Paper-thin crispy rice crepe cooked in clarified butter, served with three chutneys and sambar.'},
                    {'name': 'Filter Coffee Mousse', 'category': 'Dessert', 'price': 140.00, 'description': 'Light, airy whipped chocolate mousse infused with strong traditional South Indian chicory coffee.'}
                ]
            }
        ]

        # 3. Create Restaurants & Menu Items in Loop
        for data in restaurants_data:
            restaurant = Restaurant.objects.create(
                name=data['name'],
                owner=owner,
                city=data['city'],
                address=data['address'],
                cuisine=data['cuisine'],
                rating=data['rating'],
                image=data.get('image', '')
            )
            self.stdout.write(f"Created Restaurant: {restaurant.name} in {restaurant.city}")

            for item in data['menu']:
                FoodItem.objects.create(
                    restaurant=restaurant,
                    name=item['name'],
                    category=item['category'],
                    price=item['price'],
                    description=item['description'],
                    is_available=True
                )
            
            # Add a seed review for each restaurant
            Review.objects.create(
                user=customer,
                restaurant=restaurant,
                rating=5 if data['rating'] >= 4.7 else 4,
                comment=f"Highly recommend {restaurant.name}! Clean environment and wonderful customer service."
            )

        self.stdout.write(self.style.SUCCESS('Expanded Database Seeding Complete!'))
