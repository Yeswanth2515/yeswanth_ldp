package com.example.webapp.dao;

import com.example.webapp.entity.Category;
import jakarta.persistence.EntityManager;
import jakarta.persistence.PersistenceContext;
import java.util.List;
import org.springframework.stereotype.Repository;

@Repository
public class CategoryDAO {

    @PersistenceContext
    private EntityManager entityManager;

    public void save(Category category) {
        entityManager.persist(category);
    }

    public Category findById(int id) {
        return entityManager.find(Category.class, id);
    }

    public List<Category> findAll() {
        return entityManager.createQuery(
                "SELECT c FROM Category c",
                Category.class
        ).getResultList();
    }

    public Category update(Category category) {
        return entityManager.merge(category);
    }

    public void delete(Category category) {
        entityManager.remove(category);
    }
}