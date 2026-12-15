require_relative "lib/crawlora/futgg/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-futgg"
  spec.version = Crawlora::Futgg::VERSION
  spec.summary = "FUT.GG API client for Crawlora (33 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted FUT.GG API. Access FC 27 players, managers, prices, evolutions, objectives, and squad-building challenges. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=futgg-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-futgg", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-futgg/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
