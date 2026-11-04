package com.example.webapp.controller;

import com.example.webapp.constants.ApiConstants;
import com.example.webapp.dto.CategoryRequestDTO;
import com.example.webapp.dto.CategoryResponseDTO;
import com.example.webapp.service.CategoryService;
import jakarta.validation.Valid;
import java.util.List;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping(ApiConstants.CATEGORIES)
public class CategoryController {

    private final CategoryService categoryService;

    public CategoryController(CategoryService categoryService) {
        this.categoryService = categoryService;
    }

    @PostMapping
    public ResponseEntity<CategoryResponseDTO> create(
            @Valid @RequestBody CategoryRequestDTO request) {

        CategoryResponseDTO response = categoryService.create(request);

        return ResponseEntity
                .status(HttpStatus.CREATED)
                .body(response);
    }

    @GetMapping
    public ResponseEntity<List<CategoryResponseDTO>> findAll() {

        return ResponseEntity.ok(categoryService.findAll());
    }

    @GetMapping(ApiConstants.ID)
    public ResponseEntity<CategoryResponseDTO> findById(
            @PathVariable("id") int id) {

        return ResponseEntity.ok(categoryService.findById(id));
    }

    @PutMapping(ApiConstants.ID)
    public ResponseEntity<CategoryResponseDTO> update(
            @PathVariable("id") int id,
            @Valid @RequestBody CategoryRequestDTO request) {

        return ResponseEntity.ok(
                categoryService.update(id, request)
        );
    }

    @DeleteMapping(ApiConstants.ID)
    public ResponseEntity<Void> delete(
            @PathVariable("id") int id) {

        categoryService.delete(id);

        return ResponseEntity.noContent().build();
    }
}