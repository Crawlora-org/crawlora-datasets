package net.crawlora.datasets;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class ClientTest {
    private HttpServer server;
    private volatile int status = 200;
    private volatile String contentType = "application/json";
    private volatile String body = "{\"ok\":true}";
    private volatile long delayMillis;
    private final AtomicReference<String> seenKey = new AtomicReference<>();
    private final AtomicReference<String> seenUri = new AtomicReference<>();
    private String baseUrl;

    @BeforeEach void startServer() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            seenKey.set(exchange.getRequestHeaders().getFirst("x-api-key"));
            seenUri.set(exchange.getRequestURI().toASCIIString());
            try { if (delayMillis > 0) Thread.sleep(delayMillis); }
            catch (InterruptedException error) { Thread.currentThread().interrupt(); }
            byte[] bytes = body.getBytes(java.nio.charset.StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", contentType);
            exchange.sendResponseHeaders(status, bytes.length);
            try (var output = exchange.getResponseBody()) { output.write(bytes); }
        });
        server.start();
        baseUrl = "http://127.0.0.1:" + server.getAddress().getPort() + "/api/v1";
    }

    @AfterEach void stopServer() { if (server != null) server.stop(0); }

    @Test void platformCatalogIsAnExactAllowlistAndExposesDirectMethod() throws Exception {
        assertEquals(226, Client.OPERATION_IDS.size());
        assertEquals(List.of("datasets-airbnb-hosts-facets", "datasets-airbnb-hosts-item", "datasets-airbnb-hosts-search", "datasets-airbnb-markets-facets", "datasets-airbnb-markets-item", "datasets-airbnb-markets-nearby", "datasets-airbnb-markets-search", "datasets-antibot-domains-facets", "datasets-antibot-domains-item", "datasets-antibot-domains-search", "datasets-antibot-domains-summary", "datasets-apple-books-facets", "datasets-apple-books-item", "datasets-apple-books-search", "datasets-apple-maps-places-facets", "datasets-apple-maps-places-item", "datasets-apple-maps-places-nearby", "datasets-apple-maps-places-search", "datasets-apple-podcasts-shows-facets", "datasets-apple-podcasts-shows-item", "datasets-apple-podcasts-shows-search", "datasets-apps-charts-facets", "datasets-apps-charts-item", "datasets-apps-charts-search", "datasets-apps-facets", "datasets-apps-item", "datasets-apps-reviews-facets", "datasets-apps-reviews-item", "datasets-apps-reviews-search", "datasets-apps-search", "datasets-bbb-businesses-facets", "datasets-bbb-businesses-item", "datasets-bbb-businesses-search", "datasets-bbb-scamtracker-reports-facets", "datasets-bbb-scamtracker-reports-item", "datasets-bbb-scamtracker-reports-search", "datasets-boxofficemojo-facets", "datasets-boxofficemojo-item", "datasets-boxofficemojo-search", "datasets-chrome-extensions-changes", "datasets-chrome-extensions-facets", "datasets-chrome-extensions-history", "datasets-chrome-extensions-item", "datasets-chrome-extensions-metrics", "datasets-chrome-extensions-search", "datasets-chrome-extensions-trending", "datasets-congress-filings-facets", "datasets-congress-filings-item", "datasets-congress-filings-metrics", "datasets-congress-filings-search", "datasets-congress-transactions-facets", "datasets-congress-transactions-item", "datasets-congress-transactions-metrics", "datasets-congress-transactions-search", "datasets-creators-facets", "datasets-creators-item", "datasets-creators-search", "datasets-crunchbase-organizations-facets", "datasets-crunchbase-organizations-item", "datasets-crunchbase-organizations-search", "datasets-crunchbase-people-facets", "datasets-crunchbase-people-item", "datasets-crunchbase-people-search", "datasets-deadweb-domains-facets", "datasets-deadweb-domains-item", "datasets-deadweb-domains-search", "datasets-deadweb-domains-summary", "datasets-doordash-stores-facets", "datasets-doordash-stores-item", "datasets-doordash-stores-nearby", "datasets-doordash-stores-search", "datasets-facebook-pages-facets", "datasets-facebook-pages-item", "datasets-facebook-pages-search", "datasets-gab-accounts-facets", "datasets-gab-accounts-item", "datasets-gab-accounts-search", "datasets-gab-groups-facets", "datasets-gab-groups-item", "datasets-gab-groups-search", "datasets-github-users-facets", "datasets-github-users-item", "datasets-github-users-nearby", "datasets-github-users-search", "datasets-goodreads-authors-facets", "datasets-goodreads-authors-item", "datasets-goodreads-authors-search", "datasets-goodreads-books-facets", "datasets-goodreads-books-item", "datasets-goodreads-books-search", "datasets-google-map-businesses-facets", "datasets-google-map-businesses-item", "datasets-google-map-businesses-nearby", "datasets-google-map-businesses-search", "datasets-housing-markets-facets", "datasets-housing-markets-item", "datasets-housing-markets-search", "datasets-instagram-users-facets", "datasets-instagram-users-item", "datasets-instagram-users-search", "datasets-jobs-companies", "datasets-jobs-company-item", "datasets-jobs-facets", "datasets-jobs-item", "datasets-jobs-nearby", "datasets-jobs-search", "datasets-journalists-facets", "datasets-journalists-item", "datasets-journalists-search", "datasets-linkedin-companies-facets", "datasets-linkedin-companies-item", "datasets-linkedin-companies-search", "datasets-linkedin-products-facets", "datasets-linkedin-products-item", "datasets-linkedin-products-search", "datasets-linkedin-showcases-facets", "datasets-linkedin-showcases-item", "datasets-linkedin-showcases-search", "datasets-list", "datasets-llms-facets", "datasets-llms-item", "datasets-llms-search", "datasets-microsoft-store-apps-facets", "datasets-microsoft-store-apps-item", "datasets-microsoft-store-apps-search", "datasets-numbeo-cities-facets", "datasets-numbeo-cities-item", "datasets-numbeo-cities-search", "datasets-numbeo-countries-item", "datasets-numbeo-countries-search", "datasets-pitchbook-advisors-facets", "datasets-pitchbook-advisors-item", "datasets-pitchbook-advisors-search", "datasets-pitchbook-companies-facets", "datasets-pitchbook-companies-item", "datasets-pitchbook-companies-search", "datasets-pitchbook-funds-facets", "datasets-pitchbook-funds-item", "datasets-pitchbook-funds-search", "datasets-pitchbook-investors-facets", "datasets-pitchbook-investors-item", "datasets-pitchbook-investors-search", "datasets-pitchbook-limited-partners-facets", "datasets-pitchbook-limited-partners-item", "datasets-pitchbook-limited-partners-search", "datasets-playstation-games-facets", "datasets-playstation-games-item", "datasets-playstation-games-search", "datasets-producthunt-makers-facets", "datasets-producthunt-makers-item", "datasets-producthunt-makers-search", "datasets-producthunt-products-facets", "datasets-producthunt-products-item", "datasets-producthunt-products-search", "datasets-producthunt-trends-facets", "datasets-producthunt-trends-search", "datasets-reddit-trending-facets", "datasets-reddit-trending-item", "datasets-reddit-trending-search", "datasets-sec-companies-facets", "datasets-sec-companies-financials", "datasets-sec-companies-insider", "datasets-sec-companies-item", "datasets-sec-companies-search", "datasets-sec-institutional-positions-facets", "datasets-sec-institutional-positions-search", "datasets-starbucks-stores-facets", "datasets-starbucks-stores-item", "datasets-starbucks-stores-nearby", "datasets-starbucks-stores-search", "datasets-steam-achievements-facets", "datasets-steam-achievements-item", "datasets-steam-achievements-search", "datasets-steam-charts-facets", "datasets-steam-charts-item", "datasets-steam-charts-search", "datasets-steam-games-facets", "datasets-steam-games-item", "datasets-steam-games-search", "datasets-steam-news-facets", "datasets-steam-news-item", "datasets-steam-news-search", "datasets-steam-playercounts-facets", "datasets-steam-playercounts-item", "datasets-steam-playercounts-search", "datasets-steam-prices-facets", "datasets-steam-prices-item", "datasets-steam-prices-search", "datasets-steam-reviews-facets", "datasets-steam-reviews-item", "datasets-steam-reviews-search", "datasets-substack-facets", "datasets-substack-item", "datasets-substack-search", "datasets-techstack-facets", "datasets-techstack-item", "datasets-techstack-search", "datasets-threads-users-facets", "datasets-threads-users-item", "datasets-threads-users-search", "datasets-trustmrr-facets", "datasets-trustmrr-history", "datasets-trustmrr-item", "datasets-trustmrr-search", "datasets-trustpilot-businesses-facets", "datasets-trustpilot-businesses-item", "datasets-trustpilot-businesses-search", "datasets-truthsocial-accounts-facets", "datasets-truthsocial-accounts-item", "datasets-truthsocial-accounts-search", "datasets-twitch-streamers-facets", "datasets-twitch-streamers-item", "datasets-twitch-streamers-search", "datasets-vehicle-listings-facets", "datasets-vehicle-listings-item", "datasets-vehicle-listings-price-history", "datasets-vehicle-listings-search", "datasets-x-users-facets", "datasets-x-users-item", "datasets-x-users-search", "datasets-xbox-games-facets", "datasets-xbox-games-item", "datasets-xbox-games-search", "datasets-youtube-creators-facets", "datasets-youtube-creators-item", "datasets-youtube-creators-search"), Client.OPERATION_IDS);
        assertEquals(new java.util.TreeSet<>(Client.OPERATION_IDS), new java.util.TreeSet<>(Client.operations().keySet()));
        assertEquals(Client.OPERATION_IDS.size(), new Client("key").getOperationCount());
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertThrows(IllegalArgumentException.class, () -> client.request("instagram-search", Map.of()));
            Object result = client.request("datasets-chrome-extensions-history", Map.ofEntries(Map.entry("id", "path /one"), Map.entry("from", "value &/one")));
            assertInstanceOf(Map.class, result);
            assertEquals("test-key", seenKey.get());
            assertTrue(seenUri.get().startsWith("/api/v1/"));
            assertTrue(seenUri.get().contains("%26"), "query values should be URL encoded");
            assertTrue(seenUri.get().contains("path%20%2Fone"), "path values should be URL encoded");
        }
    }

    @Test void directMethodUsesTheSameOperationDispatch() throws Exception {
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            Object result = Client.class.getMethod("chromeExtensionsHistory", Map.class).invoke(client, Map.ofEntries(Map.entry("id", "path /one"), Map.entry("from", "value &/one")));
            assertInstanceOf(Map.class, result);
        }
    }

    @Test void returnsPlainTextWhenTheHostedResponseIsText() {
        contentType = "text/plain; charset=utf-8";
        body = "line one\nline two";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertEquals("line one\nline two", client.request("datasets-list", Map.of()));
        }
    }

    @Test void surfacesHttpErrorsAndTimeouts() {
        status = 422;
        body = "{\"code\":422,\"msg\":\"bad input\"}";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            CrawloraException error = assertThrows(CrawloraException.class,
                    () -> client.request("datasets-chrome-extensions-history", Map.ofEntries(Map.entry("id", "path /one"), Map.entry("from", "value &/one"))));
            assertEquals(422, error.statusCode());
            assertTrue(error.getMessage().contains("bad input"));
        }
        status = 200;
        delayMillis = 250;
        try (Client client = new Client("test-key", baseUrl, Duration.ofMillis(20))) {
            assertThrows(CrawloraException.class, () -> client.request("datasets-chrome-extensions-history", Map.ofEntries(Map.entry("id", "path /one"), Map.entry("from", "value &/one"))));
        }
    }

    @Test void rejectsInvalidEnumsAndClosedClientCalls() {
        assertThrows(IllegalArgumentException.class, () -> new Client("key", baseUrl, Duration.ofSeconds(1)).request("datasets-airbnb-hosts-facets", Map.ofEntries(Map.entry("facet", "__invalid_java_test_enum__"))));
        Client client = new Client("key", baseUrl, Duration.ofSeconds(1));
        client.close();
        assertThrows(IllegalStateException.class, () -> client.request("datasets-chrome-extensions-history", Map.ofEntries(Map.entry("id", "path /one"), Map.entry("from", "value &/one"))));
    }
}
