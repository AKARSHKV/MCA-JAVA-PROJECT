package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.UserRepository;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.*;

@Controller
public class AuthController {

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @GetMapping("/login")
    public String loginPage() {
        return "auth/login";
    }

    @GetMapping("/register")
    public String registerPage(Model model) {
        model.addAttribute("user", new User());
        return "auth/register";
    }

    @PostMapping("/register")
    public String registerUser(@ModelAttribute("user") @Valid User user, 
                               BindingResult bindingResult, 
                               Model model) {
        
        // 1. Check for all validation errors (including the new @NotBlank on phone)
        if (bindingResult.hasErrors()) {
            return "auth/register";
        }
        
        // 2. Check if email already exists
        if (userRepository.existsByEmail(user.getEmail())) {
            model.addAttribute("error", "Email already registered");
            return "auth/register";
        }

        // 3. Clean the phone number (Since it's mandatory, it won't be null)
        String cleanedPhone = user.getPhone().replaceAll("[^0-9]", ""); 
        if (cleanedPhone.length() == 12 && cleanedPhone.startsWith("91")) {
            cleanedPhone = cleanedPhone.substring(2); 
        } else if (cleanedPhone.length() == 11 && cleanedPhone.startsWith("0")) {
            cleanedPhone = cleanedPhone.substring(1); 
        }
        user.setPhone(cleanedPhone);

        // 4. Hash password and set defaults
        user.setPassword(passwordEncoder.encode(user.getPassword()));
        user.setRole(User.Role.STUDENT);
        user.setVerified(false);
        user.setRatingAvg(0.0);

        // 5. Save to database
        userRepository.save(user);

        return "redirect:/login?registered";
    }
}