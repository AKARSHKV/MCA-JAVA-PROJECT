package com.snapsell.snapsell.service;

import com.snapsell.snapsell.entity.Category;
import com.snapsell.snapsell.repository.CategoryRepository;
import jakarta.annotation.PostConstruct;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class CategoryService {

    @Autowired
    private CategoryRepository categoryRepository;

    @PostConstruct
    public void seedCategories() {
        if (categoryRepository.count() == 0) {
            addCategory("Books", "bi-book");
            addCategory("Electronics", "bi-laptop");
            addCategory("Cycles", "bi-bicycle");
            addCategory("Hostel Items", "bi-house-door");
            addCategory("Notes & PYQs", "bi-journal-text");
            addCategory("Furniture", "bi-lamp");
            addCategory("Clothing", "bi-bag");
            addCategory("Others", "bi-three-dots");
        }
    }

    private void addCategory(String name, String icon) {
        Category c = new Category();
        c.setName(name);
        c.setIcon(icon);
        categoryRepository.save(c);
    }

    public List<Category> getAllCategories() {
        return categoryRepository.findAll();
    }

    public Category getById(Long id) {
        return categoryRepository.findById(id).orElse(null);
    }
}