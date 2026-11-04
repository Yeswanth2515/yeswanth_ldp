package com.example.webapp.service;

import java.util.List;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.example.webapp.dao.CategoryDAO;
import com.example.webapp.dao.ProductDAO;
import com.example.webapp.entity.Category;
import com.example.webapp.entity.Product;
import com.example.webapp.exception.ProductNotFoundException;

@Service
public class ProductService {

    private static final Logger logger =
            LoggerFactory.getLogger(ProductService.class);

    private final ProductDAO productDAO;
    private final CategoryDAO categoryDAO;

    public ProductService(
            ProductDAO productDAO,
            CategoryDAO categoryDAO) {

        this.productDAO = productDAO;
        this.categoryDAO = categoryDAO;
    }

    @Transactional
    public Product saveProduct(Product product, int categoryId) {

        logger.info(
                "Creating product: {} with category id: {}",
                product.getName(),
                categoryId
        );

        Category category = categoryDAO.findById(categoryId);

        if (category == null) {
            logger.warn(
                    "Category not found with id: {}",
                    categoryId
            );

            throw new ProductNotFoundException(
                    "Category with id " + categoryId + " not found"
            );
        }

        product.setCategory(category);

        productDAO.save(product);

        logger.info(
                "Product created successfully with id: {}",
                product.getId()
        );

        return product;
    }

    @Transactional(readOnly = true)
    public Product getProduct(int id) {

        logger.info("Fetching product with id: {}", id);

        Product product = productDAO.findById(id);

        if (product == null) {

            logger.warn(
                    "Product not found with id: {}",
                    id
            );

            throw new ProductNotFoundException(
                    "Product with id " + id + " not found"
            );
        }

        return product;
    }

    @Transactional(readOnly = true)
    public List<Product> getAllProducts() {

        logger.info("Fetching all products");

        return productDAO.findAll();
    }

    @Transactional
    public Product updateProduct(
            Product product,
            int categoryId) {

        logger.info(
                "Updating product with id: {}",
                product.getId()
        );

        Product existingProduct =
                productDAO.findById(product.getId());

        if (existingProduct == null) {

            logger.warn(
                    "Product not found with id: {}",
                    product.getId()
            );

            throw new ProductNotFoundException(
                    "Product with id " +
                    product.getId() +
                    " not found"
            );
        }

        Category category = categoryDAO.findById(categoryId);

        if (category == null) {

            logger.warn(
                    "Category not found with id: {}",
                    categoryId
            );

            throw new ProductNotFoundException(
                    "Category with id " +
                    categoryId +
                    " not found"
            );
        }

        existingProduct.setName(product.getName());
        existingProduct.setPrice(product.getPrice());
        existingProduct.setCategory(category);

        logger.info(
                "Product updated successfully with id: {}",
                product.getId()
        );

        return existingProduct;
    }

    @Transactional
    public void deleteProduct(int id) {

        logger.info("Deleting product with id: {}", id);

        Product product = productDAO.findById(id);

        if (product == null) {

            logger.warn(
                    "Product not found with id: {}",
                    id
            );

            throw new ProductNotFoundException(
                    "Product with id " + id + " not found"
            );
        }

        productDAO.delete(product);

        logger.info(
                "Product deleted successfully with id: {}",
                id
        );
    }
}