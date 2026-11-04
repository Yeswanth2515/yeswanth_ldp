interface OrderRepository {
    void save(String order);
}

class MySqlOrderRepository implements OrderRepository {
    public void save(String order) {
        System.out.println("Saving order to MySQL: " + order);
    }
}

class InMemoryOrderRepository implements OrderRepository {
    public void save(String order) {
        System.out.println("Saving order in memory: " + order);
    }
}

class OrderService {
    private final OrderRepository repository;

    OrderService(OrderRepository repository) {
        this.repository = repository;
    }

    void placeOrder(String order) {
        repository.save(order);
    }
}

public class Solution {
    public static void main(String[] args) {
        OrderRepository repository = new MySqlOrderRepository();
        OrderService service = new OrderService(repository);
        service.placeOrder("Order-101");

        OrderService testService =
            new OrderService(new InMemoryOrderRepository());

        testService.placeOrder("Test-Order");
    }
}