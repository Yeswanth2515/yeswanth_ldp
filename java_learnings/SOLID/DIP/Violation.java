class MySqlOrderRepository {
    void save(String order) {
        System.out.println("Saving order to MySQL: " + order);
    }
}

class OrderService {
    private final MySqlOrderRepository repository =
        new MySqlOrderRepository();

    void placeOrder(String order) {
        repository.save(order);
    }
}

public class Violation {
    public static void main(String[] args) {
        OrderService service = new OrderService();
        service.placeOrder("Order-101");
    }
}