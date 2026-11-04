package com.example.webapp.dto;

import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@AllArgsConstructor
public class ProductResponseDTO {

    private Integer id;
    private String name;
    private double price;
    private Integer categoryId;
    private String categoryName;
}