package com.example.controller;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.RestController;
import com.example.dto.ProductRequest;
import com.example.dto.ProductResponse;
import com.example.exception.InvalidProductException;
import com.example.exception.ProductNotFoundException;
import org.springframework.http.ResponseEntity;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.DeleteMapping;
// import org.slf4j.Logger;
// import org.slf4j.LoggerFactory;
import lombok.extern.slf4j.Slf4j;
// import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RequestBody;
@Slf4j
@RestController
public class HelloController {
    // private static final Logger logger =
    //     LoggerFactory.getLogger(HelloController.class);
    @GetMapping("/hello")
    public String sayHello() {
        // logger.info("Hello endpoint called");
        log.info("Hello endpoint called");
        return "Hello, World!";
    }
    @GetMapping("/products")
    public String products() {
        log.info("Products endpoint called");
        return "List of products";
    }
    @GetMapping("/products/{id}")
    public String getProduct(@PathVariable("id") int id) {
        log.debug("Get Product endpoint called with ID: {}", id);
        return "Product ID: " + id;
    }
    @GetMapping("/users/{userId}/orders/{orderId}")
    public String getOrder(@PathVariable("userId") int userId,
                           @PathVariable("orderId") int orderId) {
        return "User ID: " + userId + ", Order ID: " + orderId;
    }
    @GetMapping("/hello/{name}")
    public String sayHelloToName(@PathVariable("name") String name) {
        return "Hello, " + name + "!";
    }
    // @GetMapping("/search")
    // public String searchProduct(@RequestParam("keyword") String keyword) {
    //     return "Searching for: " + keyword;
    // }
    @GetMapping("/search")
    public String SearchProductWithOptionalParam(@RequestParam(value = "keyword", required = false) String keyword) {
        if (keyword != null) {
            return "Searching for: " + keyword;
        } else {
            log.warn("Search endpoint called without keyword");
            return "No keyword provided";
        }
    }
    @GetMapping("/searchProducts")
    public String searchProducts(
            @RequestParam("category") String category,
            @RequestParam("sort") String sort) {
        return "Category: " + category + ", Sort: " + sort;
    }
    @GetMapping("/productreview")
    public String productReview(
        @RequestParam("productId") int productId,
        @RequestParam("reviewId") int reviewId
    ){
        return "Product: "+productId+", Review: "+reviewId;
    }
@PostMapping("/products")
public ResponseEntity<ProductResponse> createProduct(
        @RequestBody @Valid ProductRequest request) {

    ProductResponse response =
            new ProductResponse(
                    101,
                    request.getName(),
                    request.getPrice()
            );

    return ResponseEntity
            .status(HttpStatus.CREATED)
            .body(response);
}
@PutMapping("/products/{id}")
public ResponseEntity<ProductResponse> updateProduct(
        @PathVariable("id") int id,
        @RequestBody ProductRequest request) {

    ProductResponse response =
            new ProductResponse(
                    id,
                    request.getName(),
                    request.getPrice()
            );

        return ResponseEntity.ok(response);
}
@DeleteMapping("/products/{id}")
public ResponseEntity<Void> deleteProduct(
        @PathVariable("id") int id) {

    return ResponseEntity.noContent().build();
}
@GetMapping("/test-error")
public String testError() {
    throw new ProductNotFoundException("Product not found");
}
@GetMapping("/test-invalid")
public String testInvalid() {
    throw new InvalidProductException("Invalid product data");
}
}
