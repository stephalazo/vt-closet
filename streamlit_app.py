import uuid
import streamlit as st
from supabase import create_client, Client

# Page configuration
st.set_page_config(
    page_title="VT Closet",
    page_icon="👗",
    layout="wide"
)

# Connect to Supabase
@st.cache_resource
def init_supabase() -> Client:
    return create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_KEY"]
    )

supabase = init_supabase()


def extract_public_url(url_result) -> str:
    if isinstance(url_result, str):
        return url_result
    if isinstance(url_result, dict):
        return url_result.get("publicUrl") or url_result.get("public_url") or ""
    return getattr(url_result, "public_url", "") or ""


def render_listing_image(image_url: str, height_px: int = 320):
    safe_url = (image_url or "").strip()
    if safe_url.startswith("http://") or safe_url.startswith("https://"):
        st.markdown(
            f"""
            <img src="{safe_url}"
                style="
                    width: 100%;
                    height: {height_px}px;
                    object-fit: cover;
                    border-radius: 10px;
                ">
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div style="
                width: 100%;
                height: {height_px}px;
                border-radius: 10px;
                background-color: #EDE5DA;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #71665B;
                font-size: 14px;
                font-weight: 600;
            ">
                No Photo Available
            </div>
            """,
            unsafe_allow_html=True
        )
# Test Supabase connection
try:
    response = supabase.table("clothing_listings").select("id").limit(1).execute()
    
except Exception as e:
    st.error(f"Database connection error: {e}")

    
# -------------------------
# DESIGN AND COLORS
# -------------------------

st.markdown("""

<style>
    .stApp {
        background-color: #EDE7DA;
        color: #2B2421;
    }

    [data-testid="stHeader"] {
        background-color: #EDE7DA;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }

    h1, h2, h3 {
        color: #5B0808;
        font-family: sans-serif;
    }

    .brand {
        font-size: 38px;
        font-weight: 900;
        letter-spacing: -2px;
        color: #5B0808;
    }

    .tagline {
        color: #5B0808;
        font-size: 15px;
        letter-spacing: 1px;
    }

    .hero {
        background-color: #5B0808;
        padding: 35px;
        border-radius: 14px;
        margin-top: 15px;
        margin-bottom: 30px;
    }

    .hero h1 {
        font-size: 42px;
        line-height: 1.15;
        color: #FFFFFF;
    }

    .hero p {
        color: #EDE7DA;
        font-size: 16px;
    }

    .section-label {
        color: #D96D1F;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-radius: 12px;
        border-color: #E4D4C1;
    }

    
    div.stButton > button {
        border-radius: 8px;
        border: 2px solid #5B0808;
        background-color: #5B0808 !important;
        color: #FFFFFF !important;
        font-weight: 700;
        padding: 0.6rem 1.2rem;
    }

    div.stButton > button:hover {
        background-color: #F28C28 !important;
        border-color: #F28C28 !important;
        color: #2B2421 !important;
    }


    div.stButton > button:hover {
        background-color: #F28C28;
        border-color: #F28C28;
        color: #2B2421 !important;
    }

    div[data-testid="stTextInput"] input,
    div[data-testid="stSelectbox"] div[data-baseweb="select"] {
        background-color: white;
        border-radius: 8px;
    }

    .footer {
        text-align: center;
        color: #5B0808;
        padding: 30px;
        font-size: 13px;
    }

    /* Make all labels easier to read */
    label,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label,
    .stRadio label p,
    .stCheckbox label p {
        color: #2B2421 !important;
        opacity: 1 !important;
        font-weight: 600 !important;
    }

    /* Navigation text */
    div[role="radiogroup"] label p {
        color: #2B2421 !important;
        opacity: 1 !important;
    }

    /* Dropdowns */
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border-color: #D8BFAE !important;
    }

    div[data-baseweb="select"] * {
        color: #2B2421 !important;
    }

    /* Text input fields */
    input,
    textarea {
        color: #2B2421 !important;
        background-color: #FFFFFF !important;
    }

    /* Placeholder visibility */
    input::placeholder,
    textarea::placeholder {
        color: #81766A !important;
        opacity: 1 !important;
    }

    /* General text */
    .stApp,
    .stApp p,
    .stApp span {
        color: #2B2421;
    }

    /* Keep buttons readable */
    div.stButton > button {
        color: #FFFFFF !important;
    }
/* Make Submit Listing button stand out */
div[data-testid="stFormSubmitButton"] button {
    background-color: #5B0808 !important;
    color: #FFFFFF !important;
    border: 2px solid #5B0808 !important;
    border-radius: 10px !important;
    font-weight: 800 !important;
    padding: 0.7rem 1.5rem !important;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background-color: #F28C28 !important;
    color: #2B2421 !important;
    border-color: #F28C28 !important;
}

/* Style the clothing photo upload area */
div[data-testid="stFileUploader"] section {
    background-color: #EDE7DA !important;
    border: 2px dashed #5B0808 !important;
    border-radius: 10px !important;
}

/* Style the Upload button */
div[data-testid="stFileUploader"] button {
    background-color: #5B0808 !important;
    color: #FFFFFF !important;
    border: 2px solid #5B0808 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

div[data-testid="stFileUploader"] button p {
    color: #FFFFFF !important;
}

div[data-testid="stFileUploader"] button:hover {
    background-color: #F28C28 !important;
    border-color: #F28C28 !important;
}

/* Make upload instructions readable */
div[data-testid="stFileUploader"] small {
    color: #2B2421 !important;
}
/* Make text white on all burgundy buttons */
.stButton > button,
div[data-testid="stFormSubmitButton"] button,
.st-key-signin_button button {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Make sure text inside buttons is also white */
.stButton > button *,
div[data-testid="stFormSubmitButton"] button *,
.st-key-signin_button button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# LOAD LISTINGS FROM SUPABASE
# -------------------------

@st.cache_data(ttl=15)
def fetch_listings():
    response = (
        supabase.table("clothing_listings")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    items = []

    for item in response.data or []:
        image_url = item.get("image_url") or ""

        # Support both full image URLs and stored file paths
        if image_url and not image_url.startswith(("http://", "https://")):
            raw_url = supabase.storage.from_(
                "clothing-photos"
            ).get_public_url(image_url)
            image_url = extract_public_url(raw_url)

        items.append({
            "id": item.get("id"),
            "name": item.get("item_name", "Untitled Item"),
            "category": item.get("category", "Other"),
            "size": item.get("size", "N/A"),
            "price": item.get("price", 0),
            "occasion": item.get("occasion", "Casual"),
            "type": item.get("listing_type", "Sell"),
            "image": image_url
        })

    return items

   


try:
    clothing = fetch_listings()
except Exception as e:
    st.error(f"Could not load clothing listings: {e}")
    clothing = []

# -------------------------
# HEADER
# -------------------------
# HEADER
logo_col, signin_col = st.columns([5, 1])

with logo_col:
    st.image(
        "assets/vt-closet-banner.png",
        use_container_width=True
    )

with signin_col:
    st.write("")
    st.write("")
    if st.button("Sign In", key="signin_button", use_container_width=True):
        st.session_state["nav_page"] = "Sign In"

st.write("")

if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "Home"

if "browse_category" not in st.session_state:
    st.session_state["browse_category"] = "All Categories"

page = st.radio(
    "Navigation",
    ["Home", "Browse", "Sell an Item", "My Listings"],
    key="nav_page",
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()


# -------------------------
# HOME PAGE
# -------------------------

if page == "Home":

    # HOMEPAGE PHOTO CAROUSEL
    carousel_images = [
        "assets/carousel1.jpg",
        "assets/carousel2.jpg",
        "assets/carousel3.jpg"
    ]

    if "carousel_index" not in st.session_state:
        st.session_state.carousel_index = 0

    left_arrow, photo, right_arrow = st.columns([1, 10, 1])

    with left_arrow:
        st.write("")
        st.write("")
        if st.button("←", key="carousel_prev"):
            st.session_state.carousel_index = (
                st.session_state.carousel_index - 1
            ) % len(carousel_images)

    with photo:
        st.image(
            carousel_images[st.session_state.carousel_index],
            use_container_width=True
        )

    with right_arrow:
        st.write("")
        st.write("")
        if st.button("→", key="carousel_next"):
            st.session_state.carousel_index = (
                st.session_state.carousel_index + 1
            ) % len(carousel_images)
    st.markdown(
        '<p class="section-label">FIND YOUR STYLE</p>',
        unsafe_allow_html=True
    )

    st.subheader("Shop by Category")

    categories = st.columns(4)

    category_names = ["Dresses", "Tops", "Shoes", "Bottoms"]

    def go_to_category(cat_name: str):
        st.session_state["browse_category"] = cat_name
        st.session_state["nav_page"] = "Browse"

    for col, cat_name in zip(categories, category_names):
        with col:
            st.button(
                cat_name,
                key=f"category_{cat_name}",
                use_container_width=True,
                on_click=go_to_category,
                args=(cat_name,)
            )

    st.write("")
    st.divider()

    st.markdown(
        '<p class="section-label">THE LATEST FINDS</p>',
        unsafe_allow_html=True
    )

    st.header("Featured Listings")

    search = st.text_input(
        "Search clothing",
        placeholder="Try dresses, tops, heels..."
    )

    filter_columns = st.columns(3)

    with filter_columns[0]:
        selected_category = st.selectbox(
            "Category",
            ["All Categories", "Dresses", "Tops", "Shoes", "Bottoms"]
        )

    with filter_columns[1]:
        selected_size = st.selectbox(
            "Size",
            ["All Sizes", "Small", "Medium", "Large"]
        )

    with filter_columns[2]:
        selected_occasion = st.selectbox(
            "Occasion",
            ["All Occasions", "Formal", "Date Party",
             "Game Day", "Going Out", "Casual"]
        )

    filtered = clothing

    if search:
        filtered = [
            item for item in filtered
            if search.lower() in item["name"].lower()
            or search.lower() in item["category"].lower()
        ]

    if selected_category != "All Categories":
        filtered = [
            item for item in filtered
            if item["category"] == selected_category
        ]

    if selected_size != "All Sizes":
        filtered = [
            item for item in filtered
            if item["size"] == selected_size
        ]

    if selected_occasion != "All Occasions":
        filtered = [
            item for item in filtered
            if item["occasion"] == selected_occasion
        ]

    product_columns = st.columns(3)

    for index, item in enumerate(filtered):

        with product_columns[index % 3]:

            with st.container(border=True):

                render_listing_image(item["image"], height_px=320)

                st.markdown(f"**{item['name']}**")

                st.caption(
                    f"{item['category']} · Size {item['size']}"
                )

                st.markdown(
                    f"### ${item['price']}  "
                    f"<span style='font-size:13px;color:#8A7766;'>"
                    f"{item['type']}</span>",
                    unsafe_allow_html=True
                )

                st.caption(f"Occasion: {item['occasion']}")

                st.button(
                    "View item",
                    key=f"view_{index}",
                    use_container_width=True
                )

    if not filtered:
        st.info("No listings found. Try changing your filters.")


# -------------------------
# BROWSE PAGE
# -------------------------

   
elif page == "Browse":

    st.markdown(
        '<p class="section-label">EXPLORE THE MARKETPLACE</p>',
        unsafe_allow_html=True
    )

    st.title("Browse Clothing")
    st.write("Find something new for your next event.")

    # Search
    search = st.text_input(
        "Search clothing",
        placeholder="Search dresses, tops, shoes..."
    )

    # Filters
    filter_cols = st.columns(3)

    with filter_cols[0]:
        category = st.selectbox(
            "Category",
            ["All Categories", "Dresses", "Tops",
             "Bottoms", "Shoes", "Accessories"],
            key="browse_filter_category"
        )

    with filter_cols[1]:
        size = st.selectbox(
            "Size",
            ["All Sizes", "XS", "Small", "Medium",
             "Large", "XL"],
            key="browse_filter_size"
        )

    with filter_cols[2]:
        occasion = st.selectbox(
            "Occasion",
            ["All Occasions", "Formal", "Date Party",
             "Game Day", "Going Out", "Casual"],
            key="browse_filter_occasion"
        )

    # Reload database listings
    if st.button("Refresh Listings"):
        fetch_listings.clear()
        st.rerun()

    # Apply filters
    browse_items = clothing.copy()

    if search:
        browse_items = [
            item for item in browse_items
            if search.lower() in item["name"].lower()
            or search.lower() in item["category"].lower()
        ]

    if category != "All Categories":
        browse_items = [
            item for item in browse_items
            if item["category"] == category
        ]

    if size != "All Sizes":
        browse_items = [
            item for item in browse_items
            if item["size"] == size
        ]

    if occasion != "All Occasions":
        browse_items = [
            item for item in browse_items
            if item["occasion"] == occasion
        ]

    st.divider()

    st.subheader(f"Available Listings ({len(browse_items)})")

    if browse_items:

        columns = st.columns(3)

        for index, item in enumerate(browse_items):

            with columns[index % 3]:

                with st.container(border=True):

                    render_listing_image(
                        item["image"],
                        height_px=280
                    )

                    st.subheader(item["name"])

                    st.caption(
                        f"{item['category']} · Size {item['size']}"
                    )

                    st.markdown(
                        f"### ${item['price']}"
                    )

                    st.write(
                        f"Available for: {item['type']}"
                    )

                    st.write(
                        f"Occasion: {item['occasion']}"
                    )

                    if st.button(
                        "View Item",
                        key=f"browse_view_{item['id']}",
                        use_container_width=True
                    ):
                        st.session_state["selected_listing_id"] = str(
                            item["id"]
                        )

    else:
        st.info(
            "No listings found. Try changing your search or filters."
        )

    # Individual listing details
    selected_id = st.session_state.get("selected_listing_id")

    if selected_id:
        selected_item = next(
            (
                item for item in clothing
                if str(item["id"]) == selected_id
            ),
            None
        )

        if selected_item:
            st.divider()
            st.subheader("Item Details")

            detail_cols = st.columns([1, 2])

            with detail_cols[0]:
                render_listing_image(
                    selected_item["image"],
                    height_px=350
                )

            with detail_cols[1]:
                st.title(selected_item["name"])
                st.write(f"Category: {selected_item['category']}")
                st.write(f"Size: {selected_item['size']}")
                st.write(f"Price: ${selected_item['price']}")
                st.write(f"Available for: {selected_item['type']}")
                st.write(f"Occasion: {selected_item['occasion']}")

                if st.button("Close Details"):
                    del st.session_state["selected_listing_id"]
                    st.rerun()



# -------------------------
# SELL AN ITEM PAGE
# -------------------------

elif page == "Sell an Item":

    st.markdown(
        '<p class="section-label">GIVE YOUR CLOSET A SECOND LIFE</p>',
        unsafe_allow_html=True
    )

    st.title("List an Item")

    st.write("Have something you no longer wear? List it on VT Closet!")

    listing_type = st.selectbox(
        "Available for",
        ["Sell", "Rent", "Trade"]
    )
    with st.form("listing_form"):

        item_name = st.text_input("Item name")

        description = st.text_area(
            "Description",
            placeholder="Describe your item! Include details about the brand, fit, material, condition, and anything else buyers should know.",
            height=150
        )

        category = st.selectbox(
            "Category",
            ["Dresses", "Tops", "Bottoms", "Shoes", "Accessories"]
        )

        size = st.selectbox(
            "Size",
            ["XS", "Small", "Medium", "Large", "XL"]
        )

        price = st.number_input(
            "Price ($)",
            min_value=1,
            value=20
        )

        available_from = None
        available_until = None

        if listing_type == "Rent":
            st.subheader("Rental Availability")
            st.write("Select the dates your item will be available.")

            available_from = st.date_input(
                "Available from",
                value=None,
                key="available_from"
            )

            available_until = st.date_input(
                "Available until",
                value=None,
                key="available_until"
            )

        occasion = st.selectbox(
            "Occasion",
            ["Formal", "Date Party", "Game Day",
             "Going Out", "Casual"]
        )

        photo = st.file_uploader(
            "Upload a clothing photo",
            type=["jpg", "jpeg", "png"]
        )

        submitted = st.form_submit_button("Submit Listing")
    if submitted:
        if item_name.strip() and photo is not None:
            try:
                file_name = f"{uuid.uuid4()}_{photo.name}"

                supabase.storage.from_("clothing-photos").upload(
                    file_name,
                    photo.getvalue(),
                    file_options={
                        "content-type": photo.type,
                        "upsert": "false"
                    }
                )

                raw_url = supabase.storage.from_("clothing-photos").get_public_url(file_name)
                image_url = extract_public_url(raw_url)

                supabase.table("clothing_listings").insert({
                    "item_name": item_name.strip(),
                    "description": description,
                    "category": category,
                    "size": size,
                    "price": price,
                    "listing_type": listing_type,
                    "available_from": available_from.isoformat() if available_from else None,
                    "available_until": available_until.isoformat() if available_until else None,
                    "occasion": occasion,
                    "image_url": image_url
                }).execute()

                fetch_listings.clear()

                st.session_state.setdefault("user_listings", []).append({
                    "name": item_name.strip(),
                    "photo": photo.getvalue(),
                    "size": size,
                    "price": price,
                    "type": listing_type
                })

                st.success("Your listing was added successfully!")
            except Exception as e:
                st.error(f"Could not submit listing: {e}")
        else:
            st.error("Please enter an item name and upload a photo.")
       

# -------------------------
# MY LISTINGS PAGE
# -------------------------

elif page == "My Listings":

    st.title("My Listings")

    user_listings = st.session_state.get("user_listings", [])

    if user_listings:

        for item in user_listings:

            st.subheader(item["name"])
            st.image(item["photo"], width=250)
            st.write(f"Size: {item['size']}")
            st.write(f"Price: ${item['price']}")
            st.write(f"Available for: {item['type']}")
            st.divider()

    else:
        st.info("You haven't posted any clothing yet.")

        st.write("Visit Sell an Item to create your first listing!")


# -------------------------
# SIGN IN PAGE
# -------------------------
elif page == "Sign In":

    st.title("Welcome to VT Closet")
    st.write("Sign in or create an account to access your campus closet.")

    if st.session_state.get("user"):
        st.success(f"You're signed in as {st.session_state['user'].email}")

        if st.button("Sign Out"):
            supabase.auth.sign_out()
            del st.session_state["user"]
            st.rerun()

    else:
        account_choice = st.radio(
            "Choose an option",
            ["Sign In", "Create Account"],
            horizontal=True
        )

        with st.form("auth_form"):
            email = st.text_input("Email Address")
            password = st.text_input("Password", type="password")

            submitted = st.form_submit_button(
                account_choice,
                use_container_width=True
            )

            if submitted:
                if not email or not password:
                    st.error("Please enter both your email and password.")

                else:
                    try:
                        if account_choice == "Create Account":
                            response = supabase.auth.sign_up({
                                "email": email,
                                "password": password
                            })

                            if response.session:
                                st.session_state["user"] = response.user
                                st.success("Account created successfully!")
                                st.rerun()
                            else:
                                st.success(
                                    "Account created! Check your email to confirm your account."
                                )

                        else:
                            response = supabase.auth.sign_in_with_password({
                                "email": email,
                                "password": password
                            })

                            st.session_state["user"] = response.user
                            st.success("Welcome back!")
                            st.rerun()

                    except Exception as e:
                        st.error(f"Authentication failed: {e}")



# -------------------------
# FOOTER
# -------------------------

st.divider()

st.markdown(
    '<div class="footer">VT CLOSET. · MADE FOR HOKIES, BY HOKIES.</div>',
    unsafe_allow_html=True
)
