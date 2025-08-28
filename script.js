var crsr = document.querySelector("#cursor");
var blured = document.querySelector("#cursor-blur");

document.addEventListener("mousemove", function(dets) {
    crsr.style.left = dets.x  + "px";
    crsr.style.top = dets.y + "px";
    blured.style.left = dets.x - 250 + "px";
    blured.style.top = dets.y - 250 + "px"; 
});

// Select all interactive elements in the nav
var navItems = document.querySelectorAll("#nav a, #nav button");

// navItems.forEach(function(elem) {
//     elem.addEventListener("mouseenter", function() {
//         crsr.style.scale = 3;
//         crsr.style.border = "1px solid #fff";
//         crsr.style.backgroundColor = "transparent";
//     });
//     elem.addEventListener("mouseleave", function() {
//         crsr.style.scale = 1;
//         crsr.style.border = "0px solid #95C11E";
//         crsr.style.backgroundColor = "#95C11E";
//     });
// });

gsap.to("#nav", {
    backgroundColor: "#000",
    height: "90px",
    duration: "0.5",
    scrollTrigger: {
        trigger: "#nav",
        scroller: "body",
        start: "top -10%",
        scrub: 1
    }
});

gsap.to(".main", {
    backgroundColor: "#000",
    scrollTrigger: {
        trigger: ".main",
        scroller: "body",
        start: "top -25%",
        end: "top -70%",
        scrub: 2
    }
});

gsap.from("#about-us img, #about-us-in", {
    y: 50,
    opacity: 0,
    duration: 1,
    scrollTrigger: {
        trigger: "#about-us",
        scroller: "body",
        start: "top 70%",
        end: "top 65%",
        scrub: 1
    }
});

gsap.from(".card", {
    scale: 0.8,
    opacity: 0,
    duration: 0.5,
    scrollTrigger: {
        trigger: ".card",
        scroller: "body",
        start: "top 70%",
        end: "top 65%",
        scrub: 1
    }
});

gsap.from("#colon1", {
    y: -30,
    x: -30,
    scrollTrigger: {
        trigger: "#colon1",
        scroller: "body",
        start: "top 65%",
        end: "top 50%",
        scrub: 2
    }
});

gsap.from("#colon2", {
    y: 30,
    x: 30,
    scrollTrigger: {
        trigger: "#colon1",
        scroller: "body",
        start: "top 65%",
        end: "top 50%",
        scrub: 4
    }
});

gsap.from("#page-4 h1", {
    y: 50,
    scrollTrigger: {
        trigger: "#page-4 h1",
        scroller: "body",
        start: "top 60%",
        end: "top 70%",
        scrub: 3
    }
});