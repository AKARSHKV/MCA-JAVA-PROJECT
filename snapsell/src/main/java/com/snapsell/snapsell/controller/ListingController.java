package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.UserRepository;
import com.snapsell.snapsell.service.CategoryService;
import com.snapsell.snapsell.service.ListingService;
import com.snapsell.snapsell.service.ReviewService;
import com.snapsell.snapsell.service.WishlistService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.io.IOException;

@Controller
@RequestMapping("/listings")
public class ListingController {

    @Autowired
    private ListingService listingService;

    @Autowired
    private CategoryService categoryService;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private WishlistService wishlistService;

    @Autowired
    private ReviewService reviewService;

    // Browse all
    @GetMapping
    public String browse(@RequestParam(required = false) String q,
                         @RequestParam(required = false) Long category,
                         Model model) {

        if (q != null && !q.isBlank()) {
            model.addAttribute("listings", listingService.search(q));
            model.addAttribute("searchQuery", q);
        } else if (category != null) {
            model.addAttribute("listings", listingService.getByCategory(category));
            model.addAttribute("selectedCategory", category);
        } else {
            model.addAttribute("listings", listingService.getAllAvailable());
        }

        model.addAttribute("categories", categoryService.getAllCategories());
        model.addAttribute("primaryImageHelper", listingService);
        return "listing/list";
    }

    // View single
    @GetMapping("/{id}")
    public String detail(@PathVariable Long id, Model model, Authentication auth) {
        Listing listing = listingService.getById(id);
        if (listing == null) return "redirect:/listings";

        model.addAttribute("listing", listing);
        model.addAttribute("primaryImage", listingService.getPrimaryImage(listing));

        // Wishlist + canReview status
        boolean inWishlist = false;
        boolean canReview = false;
        if (auth != null) {
            User me = userRepository.findByEmail(auth.getName()).orElse(null);
            if (me != null) {
                inWishlist = wishlistService.isInWishlist(me, listing);

                if (!listing.getSeller().getId().equals(me.getId())
                        && !reviewService.hasReviewed(me.getId(), listing.getId())) {
                    canReview = true;
                }
            }
        }
        model.addAttribute("inWishlist", inWishlist);
        model.addAttribute("canReview", canReview);

        // Seller reviews + average rating
        Long sellerId = listing.getSeller().getId();
        model.addAttribute("sellerReviews", reviewService.getReviewsForSeller(sellerId));
        model.addAttribute("sellerAvgRating", reviewService.getAverageRating(sellerId));
        model.addAttribute("sellerReviewCount", reviewService.getReviewCount(sellerId));

        return "listing/detail";
    }

    // Create form
    @GetMapping("/new")
    public String createForm(Model model) {
        model.addAttribute("listing", new Listing());
        model.addAttribute("categories", categoryService.getAllCategories());
        return "listing/create";
    }

    // Handle create
    @PostMapping("/new")
    public String createListing(@ModelAttribute Listing listing,
                                @RequestParam("categoryId") Long categoryId,
                                @RequestParam("imageFile") MultipartFile imageFile,
                                Authentication auth,
                                RedirectAttributes ra) throws IOException {

        User seller = userRepository.findByEmail(auth.getName()).orElseThrow();
        listing.setCategory(categoryService.getById(categoryId));

        Listing saved = listingService.createListing(listing, imageFile, seller);

        ra.addFlashAttribute("success", "Listing posted successfully!");
        return "redirect:/listings/" + saved.getId();
    }

    // My listings
    @GetMapping("/my")
    public String myListings(Authentication auth, Model model) {
        User seller = userRepository.findByEmail(auth.getName()).orElseThrow();
        model.addAttribute("listings", listingService.getBySeller(seller));
        model.addAttribute("primaryImageHelper", listingService);
        return "listing/my-listings";
    }

    // Mark sold
    @PostMapping("/{id}/sold")
    public String markSold(@PathVariable Long id, Authentication auth, RedirectAttributes ra) {
        User user = userRepository.findByEmail(auth.getName()).orElseThrow();
        listingService.markAsSold(id, user);
        ra.addFlashAttribute("success", "Marked as sold!");
        return "redirect:/listings/my";
    }

    // Delete
    @PostMapping("/{id}/delete")
    public String delete(@PathVariable Long id, Authentication auth, RedirectAttributes ra) {
        User user = userRepository.findByEmail(auth.getName()).orElseThrow();
        listingService.delete(id, user);
        ra.addFlashAttribute("success", "Listing deleted.");
        return "redirect:/listings/my";
    }
}