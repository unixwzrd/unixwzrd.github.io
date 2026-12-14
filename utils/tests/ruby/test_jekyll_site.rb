#!/usr/bin/env ruby
# frozen_string_literal: true

# Does not start a listener, build the site, or stop an existing server.
require "bundler/setup"
require "jekyll"
require "minitest/autorun"
require "open3"
require "tmpdir"
require "yaml"
require_relative "../../../html/_plugins/set_production_url"

class JekyllSiteTest < Minitest::Test
  ROOT = File.expand_path("../../..", __dir__)
  SCRIPT = File.join(ROOT, "utils/bin/jekyll-site")

  def test_pages_deployment_waits_for_a_separate_build_and_upload_job
    workflow = YAML.safe_load_file(File.join(ROOT, ".github/workflows/jekyll.yml"))
    jobs = workflow.fetch("jobs")
    build = jobs.fetch("build")
    deploy = jobs.fetch("deploy")
    upload = build.fetch("steps").find { |step| step["uses"].to_s.start_with?("actions/upload-pages-artifact@") }
    refute_nil upload
    assert_equal "./_site", upload.fetch("with").fetch("path")
    refute build.fetch("steps").any? { |step| step["uses"].to_s.start_with?("actions/deploy-pages@") }
    assert_equal "read", build.fetch("permissions").fetch("contents")
    refute_equal "write", build.fetch("permissions")["id-token"]
    assert_equal "build", deploy.fetch("needs")
    assert_equal "github-pages", deploy.fetch("environment").fetch("name")
    assert_equal "${{ steps.deployment.outputs.page_url }}", deploy.fetch("environment").fetch("url")
    assert_equal "write", deploy.fetch("permissions").fetch("pages")
    assert_equal "write", deploy.fetch("permissions").fetch("id-token")
    steps = deploy.fetch("steps")
    assert_equal 1, steps.length, "Retrying deployment must not upload another artifact"
    assert steps.first.fetch("uses").start_with?("actions/deploy-pages@")
    assert_equal "deployment", steps.first.fetch("id")
    assert_equal "pages", workflow.fetch("concurrency").fetch("group")
    assert_equal false, workflow.fetch("concurrency").fetch("cancel-in-progress")
  end

  def test_wrapper_syntax_help_and_invalid_lan_arguments
    output, status = Open3.capture2e("bash", "-n", SCRIPT)
    assert status.success?, output
    output, status = Open3.capture2e("bash", SCRIPT, "--help")
    assert status.success?, output
    assert_includes output, "--lan HOST"
    assert_includes output, "--localhost"
    [[], ["--current"], ["http://10.0.0.67"], ["10.0.0.67:4000"]].each do |args|
      output, status = Open3.capture2e("bash", SCRIPT, "restart", "--lan", *args)
      refute status.success?, output
      assert_includes output, "--lan requires"
      refute_includes output, "Stopping Jekyll-site"
    end
    output, status = Open3.capture2e("bash", SCRIPT, "restart", "--localhost", "--lan", "xanax.local")
    refute status.success?, output
    assert_includes output, "cannot be combined"
    refute_includes output, "Stopping Jekyll-site"
  end

  def test_preview_and_current_modes_preserve_the_requested_bind_and_public_host
    function = File.read(SCRIPT)[/^start_service\(\) \{\n.*?^\}/m]
    refute_nil function
    binds = [
      ["", "false", "preview-mac", nil, "0.0.0.0", "http://preview-mac.local:4000"],
      ["", "false", "", nil, "0.0.0.0", "http://localhost:4000"],
      ["10.0.0.67", "false", "preview-mac", nil, "0.0.0.0", "http://10.0.0.67:4000"],
      ["xanax.local", "false", "preview-mac", nil, "0.0.0.0", "http://xanax.local:4000"],
      ["", "true", "preview-mac", nil, "localhost", ""],
      ["", "false", "preview-mac", "10.0.0.67", "10.0.0.67", "http://preview-mac.local:4000"],
      ["", "true", "preview-mac", "10.0.0.67", "localhost", ""],
    ]
    Dir.mktmpdir("jekyll-wrapper-test-") do |dir|
      [false, true].product(binds).each do |current, (host, local_only, local_name, bind_override, bind, url)|
        harness = <<~BASH
          BASE_DIR="$1"
          pid_file="$2/pid"
          check_running() { return 1; }
          check_port_in_use() { return 1; }
          site_build() { :; }
          local_name="$6"
          scutil() { [ -n "$local_name" ] && printf '%s\\n' "$local_name"; }
          bundle() { printf 'ENV=%s URL=%s ARGS=' "$JEKYLL_ENV" "$JEKYLL_PREVIEW_URL"; printf '<%s>' "$@"; printf '\\n'; }
          #{function}
          start_service true false "$3" "$4" "$5"
          wait
        BASH
        output, status = Open3.capture2e({ "JEKYLL_BIND_HOST" => bind_override }, "bash", "-c", harness, "wrapper-test", ROOT, dir, current.to_s, host, local_only, local_name)
        assert status.success?, output
        assert_includes output, "ENV=development URL=#{url} ARGS="
        assert_includes output, "<--host><#{bind}><--port><4000>"
        local_only == "true" ? refute_includes(output, "LAN preview:") : assert_includes(output, "no authentication")
        %w[--future --drafts --unpublished].each do |flag|
          current ? refute_includes(output, "<#{flag}>") : assert_includes(output, "<#{flag}>")
        end
      end
    end
  end

  def test_preview_url_override_is_development_only_and_production_stays_canonical
    original = ENV.to_h.slice("JEKYLL_ENV", "JEKYLL_PREVIEW_URL")
    cases = [
      ["development", "", "http://localhost:4000", "http://localhost:4000"],
      ["development", "http://10.0.0.67:4000", "http://0.0.0.0:4000", "http://10.0.0.67:4000"],
      ["production", "http://10.0.0.67:4000", "http://0.0.0.0:4000", "https://unixwzrd.ai"],
      ["production", "http://10.0.0.67:4000", "https://unixwzrd.ai", "https://unixwzrd.ai"],
    ]
    cases.each do |environment, preview, initial, expected|
      ENV["JEKYLL_ENV"] = environment
      ENV["JEKYLL_PREVIEW_URL"] = preview
      site = Struct.new(:config).new({ "url" => initial })
      Jekyll::Hooks.trigger :site, :after_init, site
      assert_equal expected, site.config["url"]
    end
  ensure
    %w[JEKYLL_ENV JEKYLL_PREVIEW_URL].each do |name|
      original.key?(name) ? ENV[name] = original[name] : ENV.delete(name)
    end
  end
end





