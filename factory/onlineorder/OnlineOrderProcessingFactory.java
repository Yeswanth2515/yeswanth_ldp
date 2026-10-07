package designpatterns.factory.onlineorder;

import java.util.HashMap;
import java.util.Map;
import java.util.function.Supplier;

public class OnlineOrderProcessingFactory {

    private static final Map<String, Supplier<OnlineOrder>> orderRegistry = new HashMap<>();

    public static void registerOrder(String type, Supplier<OnlineOrder> supplier) {
        orderRegistry.put(type.toLowerCase(), supplier);
    }

    public static OnlineOrder createOrder(String type) {

        Supplier<OnlineOrder> supplier =
                orderRegistry.get(type.toLowerCase());

        if (supplier == null) {
            throw new IllegalArgumentException(
                    "Unknown order type: " + type
            );
        }

        return supplier.get();
    }
}