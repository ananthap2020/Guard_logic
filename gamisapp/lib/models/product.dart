class Product {
  final String id;
  final String name;
  final String image;
  final double price;
  final String description;

  Product({
    required this.id,
    required this.name,
    required this.image,
    required this.price,
    required this.description,
  });
}

final List<Product> products = [
  Product(
    id: '1',
    name: 'Banana Powder',
    image: 'assets/banana_powder.png',
    price: 150,
    description: '100% natural banana powder',
  ),
  Product(
    id: '2',
    name: 'Banana Chips',
    image: 'assets/banana_chips.png',
    price: 120,
    description: 'Crispy banana chips',
  ),
  Product(
    id: '3',
    name: 'Black Pepper',
    image: 'assets/pepper_powder.png',
    price: 180,
    description: 'Organic black pepper powder',
  ),
];
