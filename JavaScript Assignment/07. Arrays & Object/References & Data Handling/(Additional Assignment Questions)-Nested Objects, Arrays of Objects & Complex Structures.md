# (Additional Assignment Questions): Nested Objects, Arrays of Objects & Complex Structures

## Nested Objects

Q1) Create a nested object for a `book` that contains `title` and a `publisher` object (with `name` and `year`). Print the publisher name.

```js
const book = {
    title: "Money Follows",
    publisher:{
        name: "Ravi Kishan",
        year: 2026
    }
}
console.log(book.publisher.name)
```

Q2) Given the following nested object, update the city to `"Hyderabad"` and add a new property `landmark` inside the address.  

```javascript
var order = {
    orderId: 101,
    customer: {
        name: "Kabir",
        address: {
            city: "Pune",
            pincode: 411001
        }
    }
};
order.customer.address.city = "Hyderabad";
order.customer.address.landmark = "Near stadium"
```

Q3) Given this object, delete the `pincode` and print the complete object after deletion.  

```javascript
var hotel = {
    name: "Sea View",
    location: {
        city: "Goa",
        pincode: 403001,
        state: "Goa"
    }
};
delete hotel.location.pincode
console.log(hotel)
```

Q4) Predict the output:

```javascript
var movie = {
    title: "Inception",
    details: {
        director: "Nolan",
        year: 2010
    }
};
movie.details.year = 2010;
movie.details.rating = 8.8;
console.log(movie.details); // {director: "Nolan",year: 2010,rating:8.8}
```

Q5) Predict the output:

```javascript
var product = {
    id: 501,
    info: {
        brand: "Sony",
        price: 45000
    }
};
delete product.info.price;
console.log(product.info.brand); // Sony
console.log(product.info.price); // undefined
```

## Arrays of Objects

Q1) Create an array of 4 `book` objects. Each book should have `title` and `price`. Print the title of the third book.

```js
let books = [
    {title: "2 States", price: 400},
    {title: "Room 105", price: 850},
    {title: "Harry Potter in Powder Gully", price: 200},
    {title: "The Secrets", price: 850}
]
console.log(books[2].title)
```

Q2) Given the following array, add a new product and then update the price of the first product to 55000.  

```javascript
var products = [
    { name: "Laptop", price: 50000 },
    { name: "Mobile", price: 20000 },
    { name: "Tablet", price: 15000 }
];
products.push({name: "TV", price: 45000})
products[0].price = 55000
```

Q3) Given this array of movies, create a new array of movies whose rating is 8 or above and sort an array in descending order.  

```javascript
var movies = [
    { title: "Interstellar", rating: 8.6 },
    { title: "Inception", rating: 8.8 },
    { title: "Tenet", rating: 7.5 },
    { title: "Dunkirk", rating: 7.8 },
    { title: "Gravity", rating: 8.7 }
];
let best = movies.filter(movie=>movie.rating>8.0)
console.log(best)
movies.sort((a,b)=>b.rating-a.rating);
console.log(movies)
```

Q4) Sort the following array of cars in ascending order of price and print the sorted array.  

```javascript
var cars = [
    { brand: "Hyundai", price: 900000 },
    { brand: "Tata", price: 750000 },
    { brand: "Honda", price: 1100000 },
    { brand: "Maruti", price: 650000 }
];
cars.sort((a,b)=>a.price-b.price)
console.log(cars)
```

Q5) From the given array of courses, calculate the total fees of all courses and also find the average fee.  

```javascript
var courses = [
    { name: "HTML", fees: 3000 },
    { name: "CSS", fees: 2500 },
    { name: "JavaScript", fees: 5000 },
    { name: "React", fees: 7000 }
];
let totalFees = 0
courses.forEach(course=>{
    totalFees+=course.fees
})
console.log("Total fees:",totalFees)
console.log("Average fee:",totalFees/courses.length)
```

Q6) Predict the output:

```javascript
var books = [
    { title: "Atomic Habits", price: 400 },
    { title: "Deep Work", price: 350 }
];
books.push({ title: "Ikigai", price: 300 });
books[0].price = 450;
console.log(books[2].title); // Ikigai
console.log(books[0].price); // 400
```

Q7) Predict the output:

```javascript
var orders = [
    { id: 1, amount: 1500 },
    { id: 2, amount: 2200 },
    { id: 3, amount: 1800 }
];
var result = [];
for (var i = 0; i < orders.length; i++) {
    if (orders[i].amount > 1600) {
        result.push(orders[i]);
    }
}
console.log(result.length); // 2
```

## Objects Inside Objects and Arrays

Q1) Create a `library` object that contains `name` and an array of `books`. Each book should have `title` and `author`. Print the author of the second book.

```js
const library = {
    name: "General library",
    books: [
        {title: "Atomic Habits", author: "James Clear"},
        {title: "Harry Potter", author: "J.K.Rowling"},
    ]
}
console.log(library.books[1].author)
```

Q2) Given the following data, print the city of the second customer.  

```javascript
var store = {
    name: "Tech World",
    customers: [
        { name: "Ravi", city: "Delhi" },
        { name: "Sneha", city: "Jaipur" },
        { name: "Harsh", city: "Mumbai" }
    ]
};
console.log(store.customers[1].city)
```

Q3) Given this complex structure, update the price of the second item and then print the complete items array.  

```javascript
var shop = {
    shopName: "Gadget Hub",
    items: [
        { name: "Mouse", price: 800 },
        { name: "Keyboard", price: 1500 },
        { name: "Monitor", price: 12000 }
    ]
};
shop.items[1].price = 1200;
console.log(shop.items)
```

Q4) Predict the output:

```javascript
var college = {
    name: "Code Institute",
    batches: [
        { id: "A1", strength: 30 },
        { id: "B1", strength: 25 }
    ]
};
college.batches[1].strength = 28;
console.log(college.batches[1].id); // B1
console.log(college.batches[1].strength); // 28
```

Q5) Predict the output:

```javascript
var platform = {
    name: "LearnHub",
    courses: [
        { title: "Python", duration: 40 },
        { title: "Java", duration: 50 },
        { title: "C++", duration: 45 }
    ]
};
var total = 0;
for (var i = 0; i < platform.courses.length; i++) {
    total += platform.courses[i].duration;
}
console.log(total); // 135
```

Q6) From the given array of products, filter the products whose price is less than 20000 and then sort the filtered products in ascending order of price.  

```javascript
var products = [
    { name: "Headphones", price: 2500 },
    { name: "Smartwatch", price: 8000 },
    { name: "Speaker", price: 3500 },
    { name: "Camera", price: 22000 },
    { name: "Powerbank", price: 1500 }
];
let cheap = products.filter(product=>product.price<20000)
cheap.sort((a,b)=>a.price-b.price)
console.log(cheap)
```

Q7) Given an array of movies, sort them in descending order of rating. Then create a new array that contains only the titles of movies with rating greater than or equal to 8.  

```javascript
var movies = [
    { title: "Avatar", rating: 7.8 },
    { title: "Endgame", rating: 8.4 },
    { title: "Joker", rating: 8.4 },
    { title: "Tenet", rating: 7.4 },
    { title: "Dune", rating: 8.0 }
];
movies.sort((a,b)=>b.rating-a.rating)
console.log(movies)
let great = movies.filter(movie=>movie.rating>=8).map(movie=>movie.title)
console.log(great)
```
