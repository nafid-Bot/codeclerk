{
    "hooks": [
        {
            "id": "hook_admin_init",
            "text": "The `admin_init` action hook triggers plugin updates and installation processes. Arguments: None"
        },
        {
            "id": "hook_wt_pklist_save_default_templates",
            "text": "The `wt_pklist_save_default_templates` action hook handles saving of default templates. Arguments: ($templates) where $templates is an array of template data to be saved."
        },
        {
            "id": "hook_admin_notices",
            "text": "The `admin_notices` action hook displays invoice number scheduling notifications. Arguments: None"
        },
        {
            "id": "hook_admin_enqueue_scripts",
            "text": "The `admin_enqueue_scripts` action hook loads required scripts and styles. Arguments: ($hook) where $hook is the current admin page."
        },
        {
            "id": "hook_woocommerce_stock_amount",
            "text": "The `woocommerce_stock_amount` filter modifies stock amounts. Arguments: ($amount) where $amount is the stock quantity value to be converted."
        },
        {
            "id": "hook_wp_ajax_wfpklist_customizer_ajax",
            "text": "The `wp_ajax_wfpklist_customizer_ajax` action hook handles customizer AJAX requests. Arguments: None - uses $_POST data for customizer settings."
        },
        {
            "id": "hook_wf_pklist_alter_find_replace",
            "text": "The `wf_pklist_alter_find_replace` filter modifies template placeholders. Arguments: ($find_replace, $template_type, $order, $template_data, $module_base) where $find_replace is patterns array, $template_type is document type, $order is WC_Order object, $template_data is template configuration, $module_base is module identifier."
        },
        {
            "id": "hook_wf_pklist_alter_order_date",
            "text": "The `wf_pklist_alter_order_date` filter modifies order date display. Arguments: ($order_date, $template_type, $order) where $order_date is the date string, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_invoice_date",
            "text": "The `wf_pklist_alter_invoice_date` filter modifies invoice date display. Arguments: ($invoice_date, $template_type, $order) where $invoice_date is the date string, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_shipping_address",
            "text": "The `wf_pklist_alter_shipping_address` filter modifies shipping address. Arguments: ($shipping_address, $template_type, $order) where $shipping_address is address array, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_billing_address",
            "text": "The `wf_pklist_alter_billing_address` filter modifies billing address. Arguments: ($billing_address, $template_type, $order) where $billing_address is address array, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_product_table_head",
            "text": "The `wf_pklist_alter_product_table_head` filter modifies product table headers. Arguments: ($columns_list_arr, $template_type, $order) where $columns_list_arr is columns array, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_package_product_name",
            "text": "The `wf_pklist_alter_package_product_name` filter modifies product names in package documents. Arguments: ($item_name, $template_type, $_product, $item, $order) where $item_name is product name, $template_type is document type, $_product is product object, $item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_item_quantiy",
            "text": "The `wf_pklist_alter_item_quantiy` filter modifies product quantities. Arguments: ($order_item_qty, $template_type, $_product, $order_item, $order) where $order_item_qty is quantity value, $template_type is document type, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_item_total_formated",
            "text": "The `wf_pklist_alter_item_total_formated` filter modifies formatted totals. Arguments: ($product_total_formated, $template_type, $product_total, $_product, $order_item, $order, $user_currency) where $product_total_formated is formatted total, $template_type is document type, $product_total is raw total, $_product is product object, $order_item is order item data, $order is WC_Order object, $user_currency is currency code."
        },
        {
            "id": "hook_wf_pklist_alter_item_tax_formated",
            "text": "The `wf_pklist_alter_item_tax_formated` filter modifies formatted tax values. Arguments: ($item_tax_formated, $template_type, $item_tax, $_product, $order_item, $order) where $item_tax_formated is formatted tax, $template_type is document type, $item_tax is raw tax value, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_subtotal_formated",
            "text": "The `wf_pklist_alter_subtotal_formated` filter modifies formatted subtotals. Arguments: ($sub_total_formated, $template_type, $sub_total, $order, $user_currency) where $sub_total_formated is formatted subtotal, $template_type is document type, $sub_total is raw subtotal, $order is WC_Order object, $user_currency is currency code."
        },
        {
            "id": "hook_wf_pklist_alter_fee",
            "text": "The `wf_pklist_alter_fee` filter modifies fee display. Arguments: ($fee_detail_html, $template_type, $fee_detail, $user_currency, $order) where $fee_detail_html is formatted fee HTML, $template_type is document type, $fee_detail is fee data, $user_currency is currency code, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_total_fee",
            "text": "The `wf_pklist_alter_total_fee` filter modifies total fee display. Arguments: ($fee_total_amount_formated, $template_type, $fee_total_amount, $user_currency, $order) where $fee_total_amount_formated is formatted total, $template_type is document type, $fee_total_amount is raw total, $user_currency is currency code, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_shipping_method",
            "text": "The `wf_pklist_alter_shipping_method` filter modifies shipping method display. Arguments: ($shipping, $template_type, $order, $user_currency) where $shipping is shipping method text, $template_type is document type, $order is WC_Order object, $user_currency is currency code."
        },
        {
            "id": "hook_wf_pklist_alter_tax_data",
            "text": "The `wf_pklist_alter_tax_data` filter modifies tax data in documents. Arguments: ($tax_data, $template_type, $tax_items, $order) where $tax_data is tax information array, $template_type is document type, $tax_items contains tax line items, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_item_quantiy_deleted_product",
            "text": "The `wf_pklist_alter_item_quantiy_deleted_product` filter modifies quantities for deleted products. Arguments: ($order_item_qty, $template_type, $order_item, $order) where $order_item_qty is quantity value, $template_type is document type, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_item_total_formated_deleted_product",
            "text": "The `wf_pklist_alter_item_total_formated_deleted_product` filter modifies formatted totals for deleted products. Arguments: ($product_total_formated, $template_type, $product_total, $order_item, $order, $user_currency) where $product_total_formated is formatted total, $template_type is document type, $product_total is raw total, $order_item is order item data, $order is WC_Order object, $user_currency is currency code."
        },
        {
            "id": "hook_wf_pklist_alter_package_item_quantiy",
            "text": "The `wf_pklist_alter_package_item_quantiy` filter modifies item quantities in package documents. Arguments: ($item_quantity, $template_type, $_product, $item, $order) where $item_quantity is quantity value, $template_type is document type, $_product is product object, $item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_package_item_total",
            "text": "The `wf_pklist_alter_package_item_total` filter modifies item totals in package documents. Arguments: ($product_total, $template_type, $_product, $item, $order) where $product_total is total value, $template_type is document type, $_product is product object, $item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_package_product_table_columns",
            "text": "The `wf_pklist_alter_package_product_table_columns` filter modifies product table columns in package documents. Arguments: ($product_row_columns, $template_type, $_product, $item, $order) where $product_row_columns is columns array, $template_type is document type, $_product is product object, $item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_product_name",
            "text": "The `wf_pklist_alter_product_name` filter modifies product names in invoice and dispatch documents. Arguments: ($order_item_name, $template_type, $_product, $order_item, $order) where $order_item_name is product name, $template_type is document type, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_add_product_variation",
            "text": "The `wf_pklist_add_product_variation` filter adds product variation details. Arguments: ($item_meta, $template_type, $_product, $order_item, $order) where $item_meta is variation data, $template_type is document type, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_item_price",
            "text": "The `wf_pklist_alter_item_price` filter modifies item prices. Arguments: ($item_price, $template_type, $_product, $order_item, $order) where $item_price is price value, $template_type is document type, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_item_price_formated",
            "text": "The `wf_pklist_alter_item_price_formated` filter modifies formatted item prices. Arguments: ($item_price_formated, $template_type, $item_price, $_product, $order_item, $order) where $item_price_formated is formatted price, $template_type is document type, $item_price is raw price, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_product_table_columns",
            "text": "The `wf_pklist_alter_product_table_columns` filter modifies product table columns. Arguments: ($product_row_columns, $template_type, $_product, $order_item, $order) where $product_row_columns is columns array, $template_type is document type, $_product is product object, $order_item is order item data, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_total_price",
            "text": "The `wf_pklist_alter_total_price` filter modifies total price values. Arguments: ($total_price, $template_type, $order) where $total_price is price value, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_total_price_in_words",
            "text": "The `wf_pklist_alter_total_price_in_words` filter modifies total price text representation. Arguments: ($total_in_words, $template_type, $order) where $total_in_words is text string, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_toggle_received_seal",
            "text": "The `wf_pklist_toggle_received_seal` filter controls received seal visibility. Arguments: ($is_enable_received_seal, $template_type, $order) where $is_enable_received_seal is boolean flag, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_received_seal_extra_text",
            "text": "The `wf_pklist_received_seal_extra_text` filter adds extra text to received seal. Arguments: ($extra_text, $template_type, $order) where $extra_text is additional text, $template_type is document type, $order is WC_Order object."
        },
        {
            "id": "hook_wf_pklist_alter_template_html",
            "text": "The `wf_pklist_alter_template_html` filter modifies template HTML before printing. Arguments: ($html, $template_type) where $html is template HTML content, $template_type is document type."
        }
    ]
}