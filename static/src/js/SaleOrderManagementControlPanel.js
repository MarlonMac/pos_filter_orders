odoo.define('pos_filter_orders.SaleOrderManagementControlPanel', function (require) {
    'use strict';

    const SaleOrderManagementControlPanel = require('pos_sale.SaleOrderManagementControlPanel');
    const Registries = require('point_of_sale.Registries');
    const SaleOrderFetcher = require('pos_sale.SaleOrderFetcher');
    const { useState } = owl;

    const PosFilterOrdersControlPanel = (SaleOrderManagementControlPanel) =>
        class extends SaleOrderManagementControlPanel {

            setup() {
                this.filterState = useState({
                    selected: (this.env.pos.config && this.env.pos.config.pos_order_filter) || 'all'
                });

                super.setup();
            }

            setFilter(mode) {
                if (this.filterState.selected !== mode) {
                    this.filterState.selected = mode;
                    SaleOrderFetcher.setSearchDomain(this._computeDomain());
                    SaleOrderFetcher.fetch();
                }
            }

            _computeDomain() {
                const domain = super._computeDomain();

                const currentFilter = this.filterState
                    ? this.filterState.selected
                    : (this.env.pos.config.pos_order_filter || 'all');

                if (currentFilter === 'confirmed') {
                    domain.push(['state', 'in', ['sale', 'done']]);
                }
                else if (currentFilter === 'to_invoice') {
                    domain.push(['invoice_status', '=', 'to invoice']);
                }

                return domain;
            }
        };

    Registries.Component.extend(SaleOrderManagementControlPanel, PosFilterOrdersControlPanel);

    return SaleOrderManagementControlPanel;
});