package com.example.webapp.service;

import com.example.webapp.dao.CategoryDAO;
import com.example.webapp.dto.CategoryRequestDTO;
import com.example.webapp.dto.CategoryResponseDTO;
import com.example.webapp.entity.Category;
import com.example.webapp.exception.ProductNotFoundException;
import java.util.List;
import java.util.stream.Collectors;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
@Service
public class CategoryService {

    private static final Logger logger =
            LoggerFactory.getLogger(CategoryService.class);

    private final CategoryDAO categoryDAO;

    public CategoryService(CategoryDAO categoryDAO) {
        this.categoryDAO = categoryDAO;
    }

    @Transactional
    public CategoryResponseDTO create(CategoryRequestDTO request) {

        logger.info("Creating category: {}", request.getName());

        Category category = new Category();
        category.setName(request.getName());

        categoryDAO.save(category);

        logger.info(
                "Category created successfully with id: {}",
                category.getId()
        );

        return toResponseDTO(category);
    }

    @Transactional(readOnly = true)
    public List<CategoryResponseDTO> findAll() {

        logger.info("Fetching all categories");

        return categoryDAO.findAll()
                .stream()
                .map(this::toResponseDTO)
                .collect(Collectors.toList());
    }

    @Transactional(readOnly = true)
    public CategoryResponseDTO findById(int id) {

        logger.info("Fetching category with id: {}", id);

        Category category = categoryDAO.findById(id);

        if (category == null) {
            logger.warn("Category not found with id: {}", id);
            throw new ProductNotFoundException("Category not found with id: " + id);
        }

        return toResponseDTO(category);
    }

    @Transactional
    public CategoryResponseDTO update(int id, CategoryRequestDTO request) {

        logger.info("Updating category with id: {}", id);

        Category category = categoryDAO.findById(id);

        if (category == null) {
            logger.warn("Category not found with id: {}", id);
            throw new ProductNotFoundException("Category not found with id: " + id);
        }

        category.setName(request.getName());

        logger.info("Category updated successfully with id: {}", id);

        return toResponseDTO(category);
    }

    @Transactional
    public void delete(int id) {

        logger.info("Deleting category with id: {}", id);

        Category category = categoryDAO.findById(id);

        if (category == null) {
            logger.warn("Category not found with id: {}", id);
            throw new ProductNotFoundException("Category not found with id: " + id);
        }

        categoryDAO.delete(category);

        logger.info("Category deleted successfully with id: {}", id);
    }

    private CategoryResponseDTO toResponseDTO(Category category) {
        return new CategoryResponseDTO(
                category.getId(),
                category.getName()
        );
    }
}