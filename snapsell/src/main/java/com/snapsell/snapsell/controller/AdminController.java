package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.ConversationRepository;
import com.snapsell.snapsell.repository.ListingRepository;
import com.snapsell.snapsell.repository.UserRepository;
import com.snapsell.snapsell.service.ListingService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.util.List;

@Controller
@RequestMapping("/admin")
public class AdminController {

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private ListingRepository listingRepository;

    @Autowired
    private ConversationRepository conversationRepository;

    @Autowired
    private ListingService listingService;

    // Dashboard
    @GetMapping
    public String dashboard(Model model) {
        long totalUsers = userRepository.count();
        long totalListings = listingRepository.count();
        long totalSold = listingRepository.findByStatus(Listing.Status.SOLD).size();
        long totalAvailable = listingRepository.findByStatus(Listing.Status.AVAILABLE).size();
        long totalConversations = conversationRepository.count();

        model.addAttribute("totalUsers", totalUsers);
        model.addAttribute("totalListings", totalListings);
        model.addAttribute("totalSold", totalSold);
        model.addAttribute("totalAvailable", totalAvailable);
        model.addAttribute("totalConversations", totalConversations);

        return "admin/dashboard";
    }

    // All Users
    @GetMapping("/users")
    public String users(Model model) {
        List<User> users = userRepository.findAll();
        model.addAttribute("users", users);
        return "admin/users";
    }

    // Block / Unblock User
    @Transactional
    @PostMapping("/users/{id}/toggle-block")
    public String toggleBlockUser(@PathVariable Long id, RedirectAttributes ra) {
        User user = userRepository.findById(id).orElse(null);
        if (user != null) {
            if (user.getRole() == User.Role.ADMIN) {
                ra.addFlashAttribute("error", "You cannot block another Admin.");
                return "redirect:/admin/users";
            }
            
            user.setBlocked(!Boolean.TRUE.equals(user.getBlocked()));
            userRepository.save(user);
            
            if (user.getBlocked()) {
                ra.addFlashAttribute("success", user.getName() + " has been blocked.");
            } else {
                ra.addFlashAttribute("success", user.getName() + " has been unblocked.");
            }
        }
        return "redirect:/admin/users";
    }

    // All Listings
    @GetMapping("/listings")
    public String listings(Model model) {
        List<Listing> listings = listingRepository.findAll();
        model.addAttribute("listings", listings);
        model.addAttribute("primaryImageHelper", listingService);
        return "admin/listings";
    }

    // Delete any listing securely
    @Transactional
    @PostMapping("/listings/{id}/delete")
    public String deleteListing(@PathVariable Long id, RedirectAttributes ra) {
        try {
            Listing listing = listingRepository.findById(id).orElse(null);
            if (listing != null) {
                listingRepository.delete(listing);
                ra.addFlashAttribute("success", "Listing deleted successfully by admin.");
            } else {
                ra.addFlashAttribute("error", "Listing not found.");
            }
        } catch (Exception e) {
            ra.addFlashAttribute("error", "Could not delete listing. It may be linked to critical data.");
        }
        return "redirect:/admin/listings";
    }
}