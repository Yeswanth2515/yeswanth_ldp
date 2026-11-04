package com.example.webapp.dao;

import java.util.List;

import org.springframework.stereotype.Repository;

import com.example.webapp.entity.Product;

import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;

@Repository
public class ProductDAO {

    @PersistenceContext
    private EntityManager entityManager;

    public void save(Product product) {

        entityManager.persist(product);
    }

    public Product findById(int id) {

        return entityManager.find(Product.class, id);
    }

    public List<Product> findAll() {

        return entityManager
                .createQuery(
                    "SELECT p FROM Product p",
                    Product.class
                )
                .getResultList();
    }

    public Product update(Product product) {

        return entityManager.merge(product);
    }

    public void delete(Product product) {

        entityManager.remove(product);
    }
}