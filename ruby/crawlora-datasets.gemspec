require_relative "lib/crawlora/datasets/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-datasets"
  spec.version = Crawlora::Datasets::VERSION
  spec.summary = "Datasets API client for Crawlora (226 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Datasets API. Access dataset catalogues, record search and lookup, facets, and dataset-specific summaries. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=datasets-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-datasets", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-datasets/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
