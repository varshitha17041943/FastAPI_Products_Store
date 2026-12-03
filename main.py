from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from database import engine, LocalSession
from model import Base, Product

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# 1. Home Page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    db = LocalSession()
    total_products = db.query(Product).count()
    featured = db.query(Product).order_by(Product.product_id.desc()).limit(3).all()
    db.close()
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"total_products": total_products, "featured": featured},
    )


# 2. Add New Product (GET form & POST submission)
@app.get("/addproducts", response_class=HTMLResponse)
def add_product_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="products.html",
        context={"error": None},
    )


@app.post("/add_product", response_class=HTMLResponse)
def add_products(
    request: Request,
    product_id: int = Form(...),
    product_name: str = Form(...),
    product_price: float = Form(...),
    product_image_url: str = Form(""),
):
    clean_name = product_name.strip()
    clean_image_url = product_image_url.strip()

    if not clean_name:
        return templates.TemplateResponse(
            request=request,
            name="products.html",
            context={"error": "Product name cannot be empty."},
        )

    if clean_image_url and not clean_image_url.startswith(("https://", "http://")):
        return templates.TemplateResponse(
            request=request,
            name="products.html",
            context={"error": "Image URL must start with http:// or https://"},
        )

    db = LocalSession()
    existing = db.query(Product).filter(Product.product_id == product_id).first()
    if existing:
        db.close()
        return templates.TemplateResponse(
            request=request,
            name="products.html",
            context={"error": f"Product ID {product_id} already exists. Please use a unique ID."},
        )

    new_product = Product(
        product_id=product_id,
        product_name=clean_name,
        product_price=product_price,
        product_image_url=clean_image_url or None,
    )
    db.add(new_product)
    db.commit()
    db.close()
    return RedirectResponse(url="/products", status_code=303)


# 3. View, Search & Sort Products
@app.get("/products", response_class=HTMLResponse)
def products(request: Request, search: str = "", sort_by: str = ""):
    db = LocalSession()
    query = db.query(Product)

    if search.strip():
        s = search.strip()
        if s.isdigit():
            query = query.filter(Product.product_id == int(s))
        else:
            query = query.filter(Product.product_name.ilike(f"%{s}%"))

    if sort_by == "price_asc":
        query = query.order_by(Product.product_price.asc())
    elif sort_by == "price_desc":
        query = query.order_by(Product.product_price.desc())
    elif sort_by == "name":
        query = query.order_by(Product.product_name.asc())
    else:
        query = query.order_by(Product.product_id.asc())

    product_list = query.all()
    db.close()

    return templates.TemplateResponse(
        request=request,
        name="products_list.html",
        context={
            "products": product_list,
            "search": search,
            "sort_by": sort_by,
        },
    )


# 4. Edit / Update Product (GET form & POST submission)
@app.get("/edit_product/{product_id}", response_class=HTMLResponse)
def edit_product_page(request: Request, product_id: int):
    db = LocalSession()
    product = db.query(Product).filter(Product.product_id == product_id).first()
    db.close()
    if not product:
        return RedirectResponse(url="/products", status_code=303)
    return templates.TemplateResponse(
        request=request,
        name="edit_product.html",
        context={"product": product, "error": None},
    )


@app.post("/edit_product/{product_id}", response_class=HTMLResponse)
def update_product(
    request: Request,
    product_id: int,
    product_name: str = Form(...),
    product_price: float = Form(...),
    product_image_url: str = Form(""),
):
    clean_name = product_name.strip()
    clean_image_url = product_image_url.strip()

    db = LocalSession()
    product = db.query(Product).filter(Product.product_id == product_id).first()
    if not product:
        db.close()
        return RedirectResponse(url="/products", status_code=303)

    if not clean_name:
        db.close()
        return templates.TemplateResponse(
            request=request,
            name="edit_product.html",
            context={"product": product, "error": "Product name cannot be empty."},
        )

    if clean_image_url and not clean_image_url.startswith(("https://", "http://")):
        db.close()
        return templates.TemplateResponse(
            request=request,
            name="edit_product.html",
            context={"product": product, "error": "Image URL must start with http:// or https://"},
        )

    product.product_name = clean_name
    product.product_price = product_price
    product.product_image_url = clean_image_url or None
    db.commit()
    db.close()
    return RedirectResponse(url="/products", status_code=303)


# 5. Delete Product
@app.post("/delete_product/{product_id}")
def delete_product(product_id: int):
    db = LocalSession()
    product = db.query(Product).filter(Product.product_id == product_id).first()
    if product:
        db.delete(product)
        db.commit()
    db.close()
    return RedirectResponse(url="/products", status_code=303)