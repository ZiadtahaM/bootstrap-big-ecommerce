# Modern Enterprise E-Commerce Storefront

Comprehensive multi-department e-commerce storefront layout built with Bootstrap 5, featuring responsive catalogs, multi-level navigation, and checkout workflows.

```mermaid
graph TD
    Client[Web Browser] --> Header[Header & Utility Bar]
    Header --> Nav[Multi-Tier Navbar & Category Dropdown]
    Client --> Carousel[Promotional Hero Banners]
    Client --> Grid[Responsive Product Grid & Deal Badges]
    Client --> Cart[Shopping Cart & Order Summary]
    Client --> Footer[Corporate Footer & Newsletter Ingestion]
```

## Key Modules

- **Header Utility Bar**: Customer support hotline, regional delivery markers, and social channel links.
- **Multi-Level Navigation**: Responsive Bootstrap navbar with category hierarchies, inline search inputs, and mobile collapsible drawer toggles.
- **Product Display Grid**: Responsive card components with discount tags, pricing typography, thumbnail carousel integration, and quick-add actions.
- **Order Pipeline**: Integrated checkout modal layouts and shopping cart previews.

## Technology Stack

- **Framework**: Bootstrap 5.2.3 (via CDN)
- **Icons**: FontAwesome 6
- **Scripting**: Vanilla JavaScript for DOM interactions and modal bindings
- **Styling**: Custom CSS overrides augmenting core Bootstrap utility classes

## Local Execution

Open `index.html` in any web browser, or run:

```bash
npx serve .
```
