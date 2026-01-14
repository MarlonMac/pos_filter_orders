# POS Filter Sales Orders

**Version:** 16.0.1.0.0  
**Odoo Version:** 16.0 Community / Enterprise

## 🚀 Overview
This module optimizes the cashier's workflow by cleaning up the "Quotation/Order" list in the Point of Sale. It allows dynamic filtering of Sales Orders, preventing cashiers from selecting Draft Quotations or orders that are not ready to be invoiced.

## ✨ Features
- **Dynamic UI Buttons:** Switch filters instantly inside the POS interface.
- **"To Invoice" Mode:** A specialized filter perfect for cashiers, showing only orders that are confirmed and ready for payment.
- **"Confirmed Only" Mode:** Hides draft quotations to reduce clutter.
- **Backend Configuration:** Administrators can set the default filter applied when the POS session starts.

## ⚙️ Configuration
1. Go to **Point of Sale** > **Configuration** > **Settings**.
2. Scroll to the **POS Interface** section (or the custom module section).
3. Find **Order Filter**.
4. Select the default behavior:
    - *Ver Todo (Estándar)*
    - *Solo Confirmadas*
    - *Solo Por Facturar*
5. Save settings.

## 🖥️ Usage
1. Open a **POS Session**.
2. Click the **"Quotation/Order"** button to view the list.
3. You will see filter buttons next to the search bar.
4. Click on **Confirmadas** or **Por Facturar** to instantly filter the list.

## 🛠️ Technical Details
- **Architecture:** Uses Odoo 16 Owl framework extensions.
- **State Management:** Uses `useState` hook for reactive UI updates.
- **Search Domain:** Extends `_computeDomain` in `SaleOrderManagementControlPanel`.
- **Performance:** Does not modify backend search logic drastically; leverages Odoo's existing indexed fields (`state`, `invoice_status`).

## 📦 Installation
1. Clone this repository into your `custom-addons` folder.
2. Update the Odoo app list.
3. Install `pos_filter_orders`.