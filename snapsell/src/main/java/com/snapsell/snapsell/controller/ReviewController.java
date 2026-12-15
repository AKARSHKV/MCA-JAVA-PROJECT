package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.UserRepository;
import com.snapsell.snapsell.service.ListingService;
import com.snapsell.snapsell.service.ReviewService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

@Controller
@RequestMapping("/reviews")
public class ReviewController {

    @Autowired
    private ReviewService reviewService;

    @Autowired
    private ListingService listingService;

    @Autowired
    private UserRepository userRepository;

    @GetMapping("/new/{listingId}")
    public String newReviewForm(@PathVariable Long listingId,
                                Authentication auth,
                                Model model,
                                RedirectAttributes ra) {

        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Listing listing = listingService.getById(listingId);

        if (listing == null) {
            ra.addFlashAttribute("error", "Listing not found.");
            return "redirect:/listings";
        }

        if (listing.getSeller().getId().equals(me.getId())) {
            ra.addFlashAttribute("error", "You can't review yourself!");
            return "redirect:/listings/" + listingId;
        }

        if (reviewService.hasReviewed(me.getId(), listingId)) {
            ra.addFlashAttribute("error", "You've already reviewed this seller.");
            return "redirect:/listings/" + listingId;
        }

        model.addAttribute("listing", listing);
        model.addAttribute("seller", listing.getSeller());
        return "review/form";
    }

    @PostMapping("/submit")
    public String submitReview(@RequestParam Long listingId,
                               @RequestParam Integer rating,
                               @RequestParam(required = false) String comment,
                               Authentication auth,
                               RedirectAttributes ra) {

        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Listing listing = listingService.getById(listingId);

        if (listing == null) {
            ra.addFlashAttribute("error", "Listing not found.");
            return "redirect:/listings";
        }

        if (listing.getSeller().getId().equals(me.getId())) {
            ra.addFlashAttribute("error", "You can't review yourself!");
            return "redirect:/listings/" + listingId;
        }

        if (rating < 1 || rating > 5) {
            ra.addFlashAttribute("error", "Rating must be between 1 and 5.");
            return "redirect:/reviews/new/" + listingId;
        }

        reviewService.createReview(me, listing.getSeller(), listing, rating, comment);

        ra.addFlashAttribute("success", "Thank you! Your review was submitted. ⭐");
        return "redirect:/listings/" + listingId;
    }
}