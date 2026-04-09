def optimize_inventory(predicted_sales, optimized_price):
    safety_stock = 20
    reorder_point = predicted_sales + safety_stock

    return {
        "Predicted Sales": predicted_sales,
        "Optimized Price": optimized_price,
        "Reorder Point": reorder_point
    }