package com.example.webapp.controller;

import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import jakarta.validation.Valid;

import com.example.webapp.constants.ApiConstants;
import com.example.webapp.dto.ProductRequestDTO;
import com.example.webapp.dto.ProductResponseDTO;
import com.example.webapp.entity.Product;
import com.example.webapp.service.ProductService;

@RestController
@RequestMapping(ApiConstants.PRODUCTS)
public class ProductController {

    private final ProductService productService;

    public ProductController(ProductService productService) {
        this.productService = productService;
    }

    @PostMapping
    public ProductResponseDTO createProduct(
            @RequestBody @Valid ProductRequestDTO request) {

        Product product = new Product();

        product.setName(request.getName());
        product.setPrice(request.getPrice());

        Product savedProduct =
                productService.saveProduct(
                        product,
                        request.getCategoryId()
                );

        return toResponseDTO(savedProduct);
    }

    @GetMapping(ApiConstants.ID)
    public ProductResponseDTO getProduct(
            @PathVariable("id") int id) {

        Product product = productService.getProduct(id);

        return toResponseDTO(product);
    }

    @GetMapping
    public List<ProductResponseDTO> getAllProducts() {

        return productService.getAllProducts()
                .stream()
                .map(this::toResponseDTO)
                .toList();
    }

    @PutMapping(ApiConstants.ID)
    public ProductResponseDTO updateProduct(
            @PathVariable("id") int id,
            @RequestBody @Valid ProductRequestDTO request) {

        Product product = new Product();

        product.setId(id);
        product.setName(request.getName());
        product.setPrice(request.getPrice());

        Product updatedProduct =
                productService.updateProduct(
                        product,
                        request.getCategoryId()
                );

        return toResponseDTO(updatedProduct);
    }

    @DeleteMapping(ApiConstants.ID)
    public String deleteProduct(
            @PathVariable("id") int id) {

        productService.deleteProduct(id);

        return "Product deleted successfully";
    }

    private ProductResponseDTO toResponseDTO(Product product) {

        return new ProductResponseDTO(
                product.getId(),
                product.getName(),
                product.getPrice(),
                product.getCategory().getId(),
                product.getCategory().getName()
        );
    }
}