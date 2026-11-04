package designpatterns.factory.onlineorder_service_loader;

import java.util.ServiceLoader;

public class OnlineOrderProcessingFactory {

    public static OnlineOrder createOrder(String orderType) {

        ServiceLoader<OnlineOrder> loader =
                ServiceLoader.load(OnlineOrder.class);

        for (OnlineOrder order : loader) {

            if (order.getOrderType().equalsIgnoreCase(orderType)) {
                return order;
            }
        }

        throw new IllegalArgumentException(
                "Unknown order type: " + orderType
        );
    }

    public static void processAllOrders() {

        ServiceLoader<OnlineOrder> loader =
                ServiceLoader.load(OnlineOrder.class);

        for (OnlineOrder order : loader) {
            order.processOrder();
        }
    }
}