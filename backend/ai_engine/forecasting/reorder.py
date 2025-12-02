# Suggest reorder quantities based on predicted demand.

class ReorderEngine:
    """Calculate suggested reorder quantities for products."""

    @staticmethod
    def suggest_reorder(predicted_sales, current_stock, safety_days=7):

        if not predicted_sales:
            return {"error": "No prediction data"}

        # ✅ FIX: Convert all predictions to float
        try:
            predicted_sales = [float(x) for x in predicted_sales]
        except Exception:
            return {"error": "Predicted sales contains non-numeric values"}

        # Now safe to calculate
        predicted_total = sum(predicted_sales)

        avg_daily = predicted_total / len(predicted_sales)

        safety_stock = avg_daily * safety_days

        suggested_qty = max(0, int(round(predicted_total + safety_stock - current_stock)))

        return {
            "predicted_total": int(round(predicted_total)),
            "avg_daily": float(round(avg_daily, 2)),
            "safety_stock": int(round(safety_stock)),
            "current_stock": current_stock,
            "suggested_reorder_qty": suggested_qty
        }
