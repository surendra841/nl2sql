SCHEMA_TEXT = """
Tables:

customers(
    customer_id integer primary key,
    customer_segment varchar
)

products(
    product_id integer primary key,
    category varchar,
    price numeric
)

orders(
    order_id uuid primary key,
    customer_id integer references customers(customer_id),
    product_id integer references products(product_id),
    quantity integer,
    order_date timestamp,
    shipping_date timestamp,
    delivery_status varchar,
    payment_method varchar,
    device_type varchar,
    channel varchar,
    shipping_address text,
    billing_address text
)

Relationships:
orders.customer_id = customers.customer_id
orders.product_id = products.product_id

Business Notes:
- revenue = orders.quantity * products.price
- monthly trend should use DATE_TRUNC('month', orders.order_date)
- customer revenue requires join between orders and products
- category revenue requires join between orders and products
- customer segment analysis requires join between orders and customers
"""