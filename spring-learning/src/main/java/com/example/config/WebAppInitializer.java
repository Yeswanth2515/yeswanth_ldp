package com.example.config;

import org.springframework.web.WebApplicationInitializer;
import org.springframework.web.context.support.AnnotationConfigWebApplicationContext;
import org.springframework.web.servlet.DispatcherServlet;

import jakarta.servlet.ServletContext;
import jakarta.servlet.ServletException;
import jakarta.servlet.ServletRegistration;

public class WebAppInitializer implements WebApplicationInitializer {

    @Override
    public void onStartup(ServletContext servletContext)
            throws ServletException {

        AnnotationConfigWebApplicationContext webContext =
                new AnnotationConfigWebApplicationContext();

        webContext.register(WebConfig.class);

        DispatcherServlet dispatcherServlet =
                new DispatcherServlet(webContext);

        ServletRegistration.Dynamic registration =
                servletContext.addServlet(
                        "dispatcher",
                        dispatcherServlet
                );

        registration.setLoadOnStartup(1);

        registration.addMapping("/");
    }
}