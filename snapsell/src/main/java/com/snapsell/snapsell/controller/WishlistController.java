package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.UserRepository;
import com.snapsell.snapsell.service.ListingService;
import com.snapsell.snapsell.service.WishlistService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

@Controller
public class WishlistController {

    @Autowired
    private WishlistService wishlistService;

    @Autowired
    private ListingService listingService;

    @Autowired
    private UserRepository userRepository;

    @GetMapping("/wishlist")
    public String viewWishlist(Authentication auth, Model model) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        model.addAttribute("items", wishlistService.getUserWishlist(me));
        model.addAttribute("primaryImageHelper", listingService);
        return "wishlist/list";
    }

    @PostMapping("/wishlist/add/{listingId}")
    public String add(@PathVariable Long listingId,
                      Authentication auth,
                      RedirectAttributes ra) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Listing listing = listingService.getById(listingId);

        if (listing == null) {
            ra.addFlashAttribute("error", "Listing not found.");
            return "redirect:/listings";
        }

        if (listing.getSeller().getId().equals(me.getId())) {
            ra.addFlashAttribute("error", "You can't wishlist your own item.");
            return "redirect:/listings/" + listingId;
        }

        boolean added = wishlistService.add(me, listing);
        if (added) {
            ra.addFlashAttribute("success", "Added to wishlist! ❤️");
        } else {
            ra.addFlashAttribute("success", "Already in your wishlist.");
        }
        return "redirect:/listings/" + listingId;
    }

    @PostMapping("/wishlist/remove/{listingId}")
    public String remove(@PathVariable Long listingId,
                         Authentication auth,
                         RedirectAttributes ra) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Listing listing = listingService.getById(listingId);

        if (listing != null) {
            wishlistService.remove(me, listing);
            ra.addFlashAttribute("success", "Removed from wishlist.");
        }
        return "redirect:/wishlist";
    }
}