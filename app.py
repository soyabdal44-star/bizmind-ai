import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="BIZMIND AI",
    page_icon="📊",
    layout="wide"
)

# Temporary data storage
if "products" not in st.session_state:
    st.session_state.products = []

if "customers" not in st.session_state:
    st.session_state.customers = []

if "orders" not in st.session_state:
    st.session_state.orders = []

if "payments" not in st.session_state:
    st.session_state.payments = []

st.title("📊 BIZMIND AI")
st.subheader("Your AI-Powered Business Manager")

menu = st.sidebar.selectbox(
    "Business Management",
    [
        "Dashboard",
        "Customers",
        "Inventory",
        "Orders",
        "Payments",
        "Reports"
    ]
)

if menu == "Dashboard":
    st.header("Business Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Customers", len(st.session_state.customers))
    col2.metric("Products", len(st.session_state.products))
    col3.metric("Orders", len(st.session_state.orders))

    revenue = sum(
        order["total"] for order in st.session_state.orders
    )

    st.metric("Total Sales", f"₹{revenue:,.2f}")

    st.success("BIZMIND AI is ready!")

elif menu == "Customers":
    st.header("Customer Management")

    with st.form("customer_form"):
        name = st.text_input("Customer Name")
        phone = st.text_input("Phone Number")
        business = st.text_input("Business Name")

        submitted = st.form_submit_button("Add Customer")

        if submitted:
            if name:
                st.session_state.customers.append({
                    "name": name,
                    "phone": phone,
                    "business": business
                })
                st.success("Customer added successfully!")
            else:
                st.warning("Customer name is required.")

    st.dataframe(pd.DataFrame(st.session_state.customers))

elif menu == "Inventory":
    st.header("Inventory Management")

    with st.form("product_form"):
        name = st.text_input("Product Name")
        stock = st.number_input("Available Stock", min_value=0, step=1)
        price = st.number_input("Selling Price", min_value=0.0)

        submitted = st.form_submit_button("Add Product")

        if submitted:
            if name:
                st.session_state.products.append({
                    "name": name,
                    "stock": stock,
                    "price": price
                })
                st.success("Product added!")
            else:
                st.warning("Enter product name.")

    st.dataframe(pd.DataFrame(st.session_state.products))

elif menu == "Orders":
    st.header("Order Management")

    customers = st.session_state.customers
    products = st.session_state.products

    if customers and products:
        with st.form("order_form"):
            customer = st.selectbox(
                "Select Customer",
                range(len(customers)),
                format_func=lambda i: customers[i]["name"]
            )

            product = st.selectbox(
                "Select Product",
                range(len(products)),
                format_func=lambda i: products[i]["name"]
            )

            quantity = st.number_input(
                "Quantity",
                min_value=1,
                step=1
            )

            submitted = st.form_submit_button("Create Order")

            if submitted:
                item = products[product]

                if quantity <= item["stock"]:
                    total = quantity * item["price"]
                    item["stock"] -= quantity

                    st.session_state.orders.append({
                        "customer": customers[customer]["name"],
                        "product": item["name"],
                        "quantity": quantity,
                        "total": total
                    })

                    st.success(f"Order created! Total: ₹{total:,.2f}")
                else:
                    st.error("Not enough stock available.")

    else:
        st.info("Add at least one customer and one product first.")

    st.dataframe(pd.DataFrame(st.session_state.orders))

elif menu == "Payments":
    st.header("Payment Tracking")

    orders = st.session_state.orders

    if orders:
        with st.form("payment_form"):
            order_id = st.selectbox(
                "Select Order",
                range(len(orders)),
                format_func=lambda i: (
                    f"{orders[i]['customer']} - ₹{orders[i]['total']}"
                )
            )

            amount = st.number_input(
                "Payment Received",
                min_value=0.0
            )

            submitted = st.form_submit_button("Record Payment")

            if submitted:
                st.session_state.payments.append({
                    "customer": orders[order_id]["customer"],
                    "amount": amount
                })
                st.success("Payment recorded!")

    else:
        st.info("Create an order before recording payments.")

    st.dataframe(pd.DataFrame(st.session_state.payments))

elif menu == "Reports":
    st.header("Business Reports")

    sales = sum(o["total"] for o in st.session_state.orders)
    received = sum(p["amount"] for p in st.session_state.payments)

    st.metric("Total Sales", f"₹{sales:,.2f}")
    st.metric("Payments Received", f"₹{received:,.2f}")
    st.metric("Outstanding Amount", f"₹{sales - received:,.2f}")

    st.info("This is an initial prototype report.")
