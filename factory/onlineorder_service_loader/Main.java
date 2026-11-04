package designpatterns.factory.onlineorder_service_loader;

public class Main {

    public static void main(String[] args) {

        if (args.length > 0) {

            // Specific order requested
            OnlineOrder order =
                    OnlineOrderProcessingFactory.createOrder(args[0]);

            order.processOrder();

        } else {

            // No order type provided → process all orders
            OnlineOrderProcessingFactory.processAllOrders();
        }
    }
}